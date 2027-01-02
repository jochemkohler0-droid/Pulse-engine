"""Reproduce the fixed Phase 2 study offline from verified checkpoints."""
import csv
import json
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path

from .data import M, collect, digest
from .experiment import DEV_END
from .sample import DAY, ROOT, START, SYMBOLS
from .simulation import SCENARIOS, Rules, simulate
from .sparse import clusters, outcome, window
from .validation import register, block_interval

BEGIN = START+DAY
POLICIES = {
    "fixed": dict(holding=15, stop=.03, target=.05),
    "dynamic": dict(holding=30, stop=.02, target=.04, trail=.02,
                    dynamic=True, deterioration=True),
}
METHODS = ("strict", "clock", "observation")


def load():
    panel, pilot, hashes = {}, {}, {}
    for symbol in SYMBOLS:
        name = symbol+"-EUR"
        panel[name] = {}
        for day in range(8):
            left = START+day*DAY
            bars, _, key = collect(ROOT, name, left, left+DAY, fetch=None)
            hashes[f"{name}/{day}"] = key
            if day:
                panel[name].update(bars)
            else:
                pilot[name] = len(bars)
    return panel, pilot, hashes


def candidates(f):
    m, d = f["momentum"], f["distance"]
    if m >= .01:
        yield "momentum"
    if d > 0:
        yield "breakout"
    for bp in (50,100):
        if m >= bp/10000 and d >= -.01:
            yield ("confirm" if d > 0 else "anticipate")+str(bp)


def scan(panel, pilot):
    coverage, hits = [], []
    batches = defaultdict(lambda: defaultdict(list))
    negatives = 0
    for name, bars in panel.items():
        stats = Counter()
        for t in range(BEGIN+60*M, DEV_END-60*M, M):
            if t not in bars:
                continue
            label = outcome(bars,t)
            stats["anchors"] += 1
            stats["unknown"] += label is None
            if label:
                stats["hits"] += 1
                hits.append(t)
            features = window(bars,t)
            for method in METHODS:
                if features[method]:
                    stats[method] += 1
                    stats[method+"_hits"] += label is True
            f = features["clock"]
            if f and f["liquid"]:
                stats["eligible"] += 1
                negatives += label is False
                for strategy in candidates(f):
                    batches[strategy][t].append((-f["momentum"],name,f["volatility"],label))
        n = pilot[name]
        bucket = "high" if n >= 1200 else "medium" if n >= 480 else "low"
        fields = ["anchors","unknown","hits","strict","strict_hits","clock",
                  "clock_hits","observation","observation_hits","eligible"]
        coverage.append(dict(market=name,pilot=n,group=bucket,minutes=len(bars),
                             **{k:stats[k] for k in fields}))
    return coverage, hits, batches, negatives


def evaluate(panel, rules, batch, strategy, policy, costs, hits, negatives):
    orders = {t:[(k,v) for _,k,v,_ in sorted(rows)] for t,rows in batch.items()}
    config = POLICIES[policy]
    if strategy == "bitcoin":
        orders = {BEGIN:[("BTC-EUR",0)]}
        config = dict(holding=10080, stop=1, target=1e6)
    result = simulate(panel, rules, orders, 1 if strategy == "bitcoin" else 2,
                      costs, start=BEGIN, end=DEV_END, **config)
    labels = [r[3] for rows in batch.values() for r in rows]
    buys = [(t,k) for t,k,q,_ in result["trades"] if q > 0]
    known = sum(x is not None for x in labels)
    pnl = result["cash"]-1000
    closes = [1000]+[v for t,v in result["equity"] if (t+M-BEGIN)%DAY == 0]
    changes = [b-a for a,b in zip(closes,closes[1:])]
    lo, hi = block_interval(changes,2,draws=500)
    return dict(strategy=strategy,policy=policy,signals=sum(map(len,orders.values())),
                hits=labels.count(True),negative=labels.count(False),unknown=labels.count(None),
                false_share=round(labels.count(False)/known,4) if known else None,
                fpr=round(labels.count(False)/negatives,5) if negatives and labels else None,
                daily_low=round(lo,3),daily_high=round(hi,3),
                missed_hits=len(hits)-labels.count(True) if strategy not in ("cash","bitcoin") else None,
                entries=len(buys),entry_clusters=clusters(t for t,_ in buys),
                missed_entries=sum(map(len,orders.values()))-len(buys),
                stale=result["stale_minutes"],exit_gaps=result["exit_gaps"],
                dust_count=len(result["dust"]),
                dust_mark_eur=round(sum(x[-1] for x in result["dust"]),4),
                residual=len(result["positions"]),drawdown_pct=round(result["drawdown"]*100,4),
                marked_pct=round((result["marked"]-1000)/10,4),
                floor_pct=round(pnl/10,4),
                net_pct=round(pnl/10,4) if result["resolved"] else None,
                eur_per_entry=round(pnl/len(buys),4) if buys and result["resolved"] else None)


def study(panel, pilot, rules):
    if any(not BEGIN <= t < DEV_END or t != b.t for bars in panel.values()
           for t,b in bars.items()):
        raise ValueError("Outside frozen development week")
    coverage, hits, batches, negatives = scan(panel,pilot)
    results = []
    for strategy in ("cash","bitcoin","momentum","breakout","anticipate50",
                     "anticipate100","confirm50","confirm100"):
        for policy in (POLICIES if strategy.startswith(("anticipate","confirm")) else ["fixed"]):
            for name,cost in SCENARIOS.items():
                row = evaluate(panel,rules,batches[strategy],strategy,policy,cost,hits,negatives)
                results.append(dict(scenario=name,**row))
    return dict(coverage=coverage, results=results, hits=len(hits), clusters=clusters(hits))


def main():
    panel, pilot, hashes = load()
    raw = json.loads(Path("rules.json").read_text())
    rules = {k:Rules(**v) for k,v in raw.items()}
    code = {p.name:digest(p.read_text()) for p in Path("pulse").glob("*.py")}
    plan = dict(files=hashes, rules=raw, source=code, protocol=digest(Path("PHASE2.md").read_text()),
                policies=POLICIES, costs={k:asdict(v) for k,v in SCENARIOS.items()},
                bounds=[BEGIN,DEV_END])
    report = register("registry",plan,lambda:study(panel,pilot,rules))
    print(digest(plan),report["hits"],report["clusters"])
    for key in ("coverage","results"):
        with open(key+".csv","w") as file:
            writer = csv.DictWriter(file,fieldnames=report[key][0],lineterminator="\n")
            writer.writeheader()
            writer.writerows(report[key])


if __name__ == "__main__":
    main()
