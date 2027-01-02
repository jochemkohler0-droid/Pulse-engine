"""Public sell-side volume checks on mature, unsealed panels."""
from decimal import Decimal as D
from pathlib import Path
import json
import sys
import time
from .extension import ASSETS

from .data import get,digest
from .depth import read,book,estimate
from .pilot_follow import PILOT,MARKETS
from .mature import DURATIONS,PANELS
from .validation import register


def inspect(rows,left,qty,price):
    trades={}
    for x in rows:
        if trades.setdefault(x["id"],x)!=x:
            raise ValueError("Conflicting duplicate")
    if len(rows)>=1000:
        return dict(status="truncated")
    if any(not left<=x["timestamp"]<left+60000 for x in trades.values()):
        return dict(status="invalid time")
    sales=[x for x in trades.values() if x["side"]=="sell"]
    units=sum(D(x["amount"]) for x in sales)
    result=dict(status="observed" if sales else "no observed sells",start=left,
                count=len(trades),sales=len(sales),capacity=units>=100*qty)
    if sales:
        vwap=sum(D(x["amount"])*D(x["price"]) for x in sales)/units
        result.update(sell_units=str(units),vwap=str(vwap),gross_bp=float((vwap/price-1)*10000),
                      proxy_bp=float((vwap/price*D(".9985")*D(".9975")/D("1.0025")-1)*10000))
    return result


def run(folder=PILOT):
    root=Path("data/exit_audit")
    if folder != PILOT:
        if folder.name not in PANELS or time.time_ns()-int(folder.name)<1448*60*10**9:
            raise ValueError("Unregistered or incomplete panel")
        root=root/folder.name
    root.mkdir(parents=True,exist_ok=True)
    rules={r["market"]:r for r in read(folder,"markets")["data"]}
    results={}
    for k in (MARKETS if folder==PILOT else ASSETS):
        row=read(folder,"0-"+k if folder==PILOT else k+"-0")
        bids,asks=book(row,k)
        fill=estimate(asks,bids,250,rules[k])
        if fill["status"]!="complete":
            results[k]=dict(status=fill["status"])
            continue
        for n in DURATIONS:
            left=row["data"]["timestamp"]//10**6+1+n*60000
            path=f"{k}/trades?start={left}&end={left+59999}&limit=1000"
            rows=get(path)
            key=f"{k}-{n}"
            (root/(key+".json")).write_text(json.dumps(dict(path=path,rows=rows)))
            results[key]=dict(sha=digest(rows),**inspect(rows,left,fill["units"],fill["entry_vwap"]))
    return results


if __name__=="__main__":
    folder=PILOT if len(sys.argv)==1 else Path("data/extension")/str(int(sys.argv[1]))
    plan=dict(protocol=digest(Path("EXIT-AUDIT.md").read_text()),code=digest(Path(__file__).read_text()),
              source=folder.name,inputs={p.name:digest(p.read_text()) for p in folder.glob("*.json")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:run(folder))
