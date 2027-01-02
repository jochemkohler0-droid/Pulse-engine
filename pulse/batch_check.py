"""Conditional descriptive controls across four unsealed three-asset panels."""
import itertools
import json
import random
from pathlib import Path
from statistics import mean
from .data import digest
from .validation import register

BATCHES=("97287cfe","c37956c7","04abd514","e41829a4")
FLAGS=("book","flow","turnover","acceleration","persistent","depth","refill_proxy",
       "spread","volatility","divergence","joint")


def compare(groups):
    contrasts=[]
    for pairs in groups:
        values=[v for flag,v in pairs]
        chosen=[v for flag,v in pairs if flag]
        if not 0<len(chosen)<len(values):
            continue
        means=[mean(x) for x in itertools.combinations(values,len(chosen))]
        contrasts.append((mean(chosen),mean(values),
                          mean(random.Random(7).sample(values,len(chosen))),
                          min(means),max(means)))
    return dict(clusters=len(contrasts),**{k:round(mean(v),4) for k,v in zip(
        ("selected","eligible","seed7","random_min","random_max"),zip(*contrasts))})


def summarize(runs):
    result={}
    for minutes in ("1","5"):
        for h in ("10","30","60","300"):
            cells=[]
            for r in runs:
                data=r[minutes]["data"]
                if any(d["rows"][h]["status"]!="complete" for d in data.values()):
                    raise ValueError("Incomplete execution requires separate audit")
                cells.append([(d["features"]["flags"],d["rows"][h]["net"])
                              for d in data.values() if d["features"]["flags"]])
            result[f"{minutes}m-{h}s"]={key:compare([
                [(flags[key],v) for flags,v in cell] for cell in cells]) for key in FLAGS}
    return result


if __name__=="__main__":
    paths=[]
    for prefix in BATCHES:
        path,=Path("registry").glob(prefix+"*/result.json")
        paths.append(path)
    plan=dict(inputs={p.parent.name:digest(p.read_text()) for p in paths},
              specification=digest(Path("DEC22-NOON-PLAN.md").read_text()),
              source=digest(Path(__file__).read_text()))
    print(digest(plan))
    register("registry",plan,lambda:summarize([json.loads(p.read_text()) for p in paths]))
