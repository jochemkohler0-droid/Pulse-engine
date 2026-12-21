"""Secondary development horizon comparison with fixed decision times."""
import json
import random
from pathlib import Path
from statistics import mean
from .data import M,digest
from .extension import ASSETS
from .pilot import BEGIN,DAY,DEV_END,load
from .simulation import Rules,fill,SCENARIOS
from .validation import register

TIMES = (1,5,15,30,60,240,1440)


def trade(series,start,n,rule):
    if start < BEGIN or start+n*M >= DEV_END:
        raise ValueError("Outside development")
    entry,exit_bar = series.get(start),series.get(start+n*M)
    if not entry or not exit_bar:
        return {"status":"missing"}
    gross = 10000*(exit_bar.open/entry.open-1)
    path = [series.get(start+i*M) for i in range(n)]
    row = dict(gross=gross,status="capacity")
    if all(path):
        row.update(mfe=10000*(max(b.high for b in path)/entry.open-1),
                   mae=10000*(min(b.low for b in path)/entry.open-1))
    for key in ("base","conservative"):
        costs = SCENARIOS[key]
        buy = fill(entry,rule,250,None,costs)
        if not buy or -buy[1]<249.75:
            continue
        sale = fill(exit_bar,rule,0,buy[0],costs)
        if sale and sale[0]==buy[0]:
            row[key] = 10000*(sale[1]/-buy[1]-1)
    if "base" in row:
        row["status"] = "supported"
    return row


def describe(rows):
    result = dict(n=len(rows))
    for key in ("gross","base","conservative","mae","mfe"):
        sample = [r[key] for r in rows if key in r]
        result[key] = dict(n=len(sample),bp=round(mean(sample),3) if sample else None,
                           wins=sum(x>0 for x in sample) if key in ("base","gross") else None)
    return result


def evaluate(panel,rules):
    rows = []
    for day in range(6):
        t = BEGIN+day*DAY+720*M
        for k in ASSETS:
            s = panel[k]
            pre = [s.get(t-i*M) for i in range(1,6)]
            flags = {}
            if all(pre):
                flags = dict(momentum=pre[0].close>pre[-1].open,
                             turnover=sum(b.volume*b.close for b in pre)>=10000)
                flags["joint"] = all(flags.values())
            rows.append(dict(t=t,market=k,flags=flags,
                             paths={n:trade(s,t+M,n,rules[k]) for n in TIMES}))
    pool = [r for r in rows if r["flags"]]
    groups = dict(unconditional=rows,eligible=pool)
    for key in ("momentum","turnover","joint"):
        group = [r for r in pool if r["flags"][key]]
        groups[key] = group
        groups[key+"_random"] = random.Random(7).sample(pool,len(group))
    return dict(rows=rows,summary={k:{n:describe([r["paths"][n] for r in group])
                                      for n in TIMES} for k,group in groups.items()})


if __name__ == "__main__":
    panel,_,hashes = load()
    raw = json.loads(Path("rules.json").read_text())
    plan = dict(data=hashes,rules=raw,protocol=digest(Path("LONGER.md").read_text()),
                code={p.name:digest(p.read_text()) for p in Path("pulse").glob("*.py")})
    print(digest(plan))
    result = register("registry",plan,lambda:evaluate(panel,{k:Rules(**v) for k,v in raw.items()}))
    for k,g in result["summary"].items():
        print(k,[(n,x["base"]["n"],x["base"]["bp"]) for n,x in g.items()])
