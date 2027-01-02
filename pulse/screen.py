"""Frozen secondary screens. No network or holdout reader."""
import json
from collections import defaultdict
from pathlib import Path

from .data import M, digest
from .pilot import BEGIN, DEV_END, SCENARIOS, Rules, evaluate, load, outcome, window
from .validation import register

NAMES = ("compression", "reversal", "volume", "lag")


def signals(history, feature, btc):
    momentum = feature["momentum"]
    if len(history) >= 26 and feature["distance"] > 0:
        tail = history[-26:]
        squares = [(b.close/a.close-1)**2 for a,b in zip(tail,tail[1:])]
        if sum(squares[-5:])*16 < sum(squares[:-5]):
            yield "compression"
    if momentum <= -.02:
        yield "reversal"
    prior = sum(b.volume for b in history[:-1])
    if momentum > 0 and prior and history[-1].volume*(len(history)-1) >= 3*prior:
        yield "volume"
    if btc is not None and btc >= .005 and 0 < momentum < btc/2:
        yield "lag"


def run(panel, rules):
    if any(not BEGIN <= t < DEV_END or t != b.t for s in panel.values() for t,b in s.items()):
        raise ValueError("Invalid partition")
    batches = {name:defaultdict(list) for name in NAMES}
    next_time = {}
    hits = []
    negatives = 0
    benchmark = panel["BTC-EUR"]
    for t in range(BEGIN+60*M, DEV_END-60*M, M):
        btc = None
        if all(t-i*M in benchmark for i in range(6)):
            btc = benchmark[t].close/benchmark[t-5*M].close-1
        for symbol, bars in panel.items():
            if t not in bars:
                continue
            label = outcome(bars,t)
            if label:
                hits.append(t)
            f = window(bars,t)["clock"]
            if not f or not f["liquid"]:
                continue
            negatives += label is False
            history = [bars[i] for i in range(t-60*M,t+M,M) if i in bars]
            for name in signals(history,f,btc):
                key = name,symbol
                if t >= next_time.get(key,0):
                    next_time[key] = t+60*M
                    batches[name][t].append((-f["momentum"],symbol,f["volatility"],label))
    return [dict(scenario=scenario,**evaluate(panel,rules,batch,name,"fixed",cost,hits,negatives))
            for name,batch in batches.items() for scenario,cost in SCENARIOS.items()]


if __name__ == "__main__":
    panel, _, hashes = load()
    raw = json.loads(Path("rules.json").read_text())
    plan = dict(files=hashes, rules=raw, specification=digest(Path("FOLLOWUP.md").read_text()),
                source={p.name:digest(p.read_text()) for p in Path("pulse").glob("*.py")})
    rules = {k: Rules(**v) for k,v in raw.items()}
    print(digest(plan),flush=True)
    for row in register("registry",plan,lambda:run(panel,rules)):
        print(*(row[k] for k in ("strategy","scenario","signals","entries","hits","net_pct","dust_mark_eur")))
