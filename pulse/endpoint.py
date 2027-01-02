"""Fixed endpoint audit. Primary output is preserved from cohort.append."""
import ast
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import correlation, mean, median, StatisticsError
from .cohort import classify, STORE, ROOT, LIMIT, HOUR, MARKETS
from .data import digest
from .validation import register


def load(p):
    return json.loads(p.read_text())


def verify(ids):
    if len(ids)!=LIMIT or any(b-a<6*HOUR for a,b in zip(ids,ids[1:])):
        raise ValueError("Invalid endpoint")
    for stamp in ids:
        path=STORE/f"{stamp}.json"
        if not path.exists() and stamp==ids[-1]:
            continue
        record=load(path)
        raw={p.name:digest(load(p)) for p in (ROOT/str(stamp)).glob("*.json")}
        if record["id"]!=stamp or record["hashes"]!=raw:
            raise ValueError(f"Fingerprint mismatch {stamp}")


def stats(rows):
    if not rows:
        return dict(n=0)
    net=[float(r["net_bp"]) for r in rows]
    return dict(n=len(net),wins=sum(x>0 for x in net),net=mean(net),
                stress=mean(net)-20,best=max(net),worst=min(net),
                gross=mean(float(r["gross_bp"]) for r in rows),
                spread=mean(float(r["spread_bp"]) for r in rows),
                static=mean(float(r["static_net_bp"]) for r in rows))


def matched(rows,sim):
    groups=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    for r in rows:
        key=(r["session"],r["round"]) if sim else (r["market"],r["band"])
        groups[key][r["group"]][r["session"]].append(float(r["net_bp"]))
    diffs=[]
    sessions=set()
    for g in groups.values():
        if "strong" in g and "neutral" in g:
            def average(k):
                sessions.update(g[k])
                return mean(mean(v) for v in g[k].values())
            diffs.append(average("strong")-average("neutral"))
    return dict(matched=len(diffs),difference_bp=mean(diffs) if diffs else None,
                attempts=len(sessions),dates=len({r["date"] for r in rows if r["session"] in sessions}))


def bounds(values):
    return [min(values),median(values),max(values)] if values else None


def report(records,primary):
    rows=[]
    lag=[]
    for record in records:
        stamp=record["id"]
        for p in (ROOT/str(stamp)).glob("*-EUR.json"):
            quote=load(p)
            lag.append((quote["received"]-quote["data"]["timestamp"])/1e6)
        for r in record["rows"]:
            rows.append(dict(**r,session=stamp,band=r["entry_ns"]//(6*HOUR)%4,
                             date=r["entry_ns"]//(24*HOUR),group=classify(r)))
    def key(r):
        return (r["session"],r["market"],r["round"])
    complete=[r for r in rows if r["status"]=="complete"]
    common={k for k,n in Counter(key(r) for r in complete if r["static_status"]=="complete").items() if n==4}
    sizes={}
    for b in (50,250,500,1000):
        subset=[r for r in rows if r["budget"]==b]
        sizes[b]=dict(status=dict(Counter(r["status"] for r in subset)),
                      common=stats([r for r in subset if key(r) in common]))
    main=[r for r in complete if r["budget"]==250]
    contrasts={}
    for sim,label in enumerate(("within_market","simultaneous")):
        result=matched(main,sim)
        for k,v in primary[label].items():
            if result[k]!=v and (v is None or result[k] is None or abs(v-result[k])>1e-8):
                raise ValueError("Contrast mismatch")
        omitted={d:matched([r for r in main if r["date"]!=d],sim) for d in sorted({r["date"] for r in main})}
        contrasts[label]=dict(full=result,omit=omitted)
    markets={}
    for m in MARKETS:
        pool=[r for r in main if r["market"]==m]
        pairs=defaultdict(dict)
        for r in pool:
            pairs[r["session"]][r["round"]]=float(r["net_bp"])
        both=[p for p in pairs.values() if len(p)==2]
        try:
            rho=correlation([p[0] for p in both],[p[1] for p in both])
        except StatisticsError:
            rho=None
        markets[m]=dict(summary=stats(pool),pairs=len(both),rho=rho,
                        bands={b:dict(Counter(r["group"] for r in pool if r["band"]==b)) for b in range(4)})
    return dict(primary=primary,rejected={r["id"]:r["error"] for r in records if "error" in r},
                lag_ms=bounds(lag),seconds=bounds([r["seconds"] for r in main]),
                sizes=sizes,markets=markets,contrasts=contrasts,
                groups={g:stats([r for r in main if r["group"]==g]) for g in ("strong","neutral","other","insufficient")})


if __name__=="__main__":
    files=sorted(STORE.glob("*.json"))
    verify([int(p.stem) for p in files])
    output=Path("ENDPOINT.txt").read_text()
    primary=ast.literal_eval(output.splitlines()[-1])
    plan=dict(original=output,inputs={str(p):digest(load(p)) for p in files},
              files={f:digest(Path(f).read_text()) for f in
                     ("ENDPOINT-NOTES.md","pulse/endpoint.py","pulse/cohort.py","pulse/depth.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:report([load(p) for p in files],primary))
