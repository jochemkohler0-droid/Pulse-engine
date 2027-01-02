"""Separate changes in observed taker purchases and sales."""
import json
from pathlib import Path
from .batch_check import compare
from .data import digest
from .depth import read, flow
from .extension import ASSETS,HORIZONS
from .validation import register

KEYS=("rising","accelerating","persistent","joint","selling_decline")
RUNS=("97287cfe","c37956c7","04abd514","e41829a4")


def split(tape,imbalance):
    end=tape["received"]//10**6
    f=flow(tape)
    buys=[0.]*3
    sells=[0.]*3
    for trade in {x["id"]:x for x in tape["data"]}.values():
        index=(trade["timestamp"]-end+60000)//20000
        if 0<=index<3:
            side=buys if trade["side"]=="buy" else sells
            side[index]+=float(trade["amount"])*float(trade["price"])
    flags={}
    if f["spans_start"] and f["observed"]>=5 and all(b+s>0 for b,s in zip(buys,sells)):
        rising=buys[0]<buys[1]<buys[2]
        accelerating=buys[2]-buys[1]>buys[1]-buys[0]
        persistent=all(b>s for b,s in zip(buys,sells))
        flags=dict(rising=rising,accelerating=accelerating,persistent=persistent,
                   joint=rising and accelerating and persistent and imbalance>=.2,
                   selling_decline=sells[-1]<sells[0] and buys[-1]<=buys[0])
    return dict(buy=buys,sell=sells,flags=flags)


def study(paths):
    records={}
    for p in paths:
        plan=json.loads(p.with_name("plan.json").read_text())
        panel=plan["capture"]
        records[panel]={}
        for k,row in json.loads(p.read_text())["1"]["data"].items():
            folder=Path("data/extension")/panel
            name=k+"-tape"
            if digest(json.loads((folder/(name+".json")).read_text()))!=plan["hashes"][name+".json"]:
                raise ValueError("Input changed")
            f=split(read(folder,name),row["features"]["book_imbalance"])
            records[panel][k]=dict(**f,net={h:row["rows"][str(h)]["net"] for h in HORIZONS})
    summary={}
    for key in KEYS:
        groups=[[r for r in group.values() if r["flags"]] for group in records.values()]
        summary[key]=dict(selected=sum(r["flags"][key] for g in groups for r in g),
            eligible=sum(map(len,groups)),contrasts={h:compare([
                [(r["flags"][key],r["net"][h]) for r in g] for g in groups]) for h in HORIZONS})
    return dict(records=records,summary=summary)


if __name__=="__main__":
    import sys
    paths=[]
    for prefix in (*RUNS,sys.argv[1]):
        p,=Path("registry").glob(prefix+"*/result.json")
        paths.append(p)
    plan=dict(spec=digest(Path("BUY-PRESSURE.md").read_text()),
              inputs={str(p):digest(p.read_text()) for p in paths},
              sources={p:digest(Path(p).read_text()) for p in
                       ("pulse/buy_pressure.py","pulse/batch_check.py","pulse/depth.py")})
    print(digest(plan))
    for k,v in register("registry",plan,lambda:study(paths))["summary"].items():
        print(k,v["selected"],v["eligible"],v["contrasts"][300])
