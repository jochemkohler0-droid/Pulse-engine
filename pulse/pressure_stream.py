"""Three point-in-time depth readings paired with archived public flow."""
import hashlib
import json
import sys
from pathlib import Path
from .batch_check import compare
from .sync_replay import apply, book, D, S, ASSETS
from .validation import register
from .data import digest


def snapshots(messages,k):
    end=messages[0]["received"]+75*S
    values=[]
    i=1
    bid=ask=None
    for target in (end-2*S,end-S,end):
        while i<len(messages) and messages[i]["received"]<=target:
            x=messages[i]["data"]
            i+=1
            if x.get("market")!=k:
                continue
            if x["event"]=="snapshot":
                bid,ask=map(dict,book(messages[i-1],k))
                low,high=min(bid),max(ask)
                nonce=initial=x["nonce"]
                stamp=x["timestamp"]
            elif x["event"]=="book" and bid is not None:
                if x["nonce"]<=initial and nonce==initial:
                    continue
                if x["nonce"]!=nonce+1:
                    raise ValueError("Gap")
                nonce=x["nonce"]
                apply(bid,x["bids"])
                apply(ask,x["asks"])
                stamp=x["timestamp"]
        if not bid or not ask or not 0<=target-stamp<=2*S or max(bid)>=min(ask):
            raise ValueError("Invalid mark")
        b=sorted(bid,reverse=True)[:10]
        a=sorted(ask)[:10]
        if len(b)<10 or len(a)<10 or b[-1]<low or a[-1]>high:
            raise ValueError("Unknown depth")
        left=sum(p*bid[p] for p in b)
        right=sum(p*ask[p] for p in a)
        values.append(float((left-right)/(left+right)))
    return values


def study(paths):
    panels={}
    for p in paths:
        plan=json.loads((p/"plan.json").read_text())
        raw=(Path("data/ws")/plan["file"]).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=plan["sha"]:
            raise ValueError("Tape changed")
        messages=[json.loads(line) for line in raw.splitlines()]
        panel=panels[p.name]={}
        result=json.loads((p/"result.json").read_text())
        for k in ASSETS:
            r=result[k]
            if "rejected" in r:
                panel[k]=r
                continue
            try:
                v=snapshots(messages,k)
            except ValueError as e:
                panel[k]=dict(rejected=str(e))
                continue
            flags=dict(final=v[-1]>=.2,sustained=min(v)>=.2)
            b,a=D(r["buy_eur"]),D(r["sell_eur"])
            if r["trade_count"]>=5 and b+a>0:
                flow=(b-a)/(b+a)>=D(".7")
                flags.update(flow=flow,joint=flow and flags["final"],both=flow and flags["sustained"])
            panel[k]=dict(values=v,flags=flags,net={h:float(o["net_bp"]) for h,o in r["outcomes"].items()})
    summary={}
    for key in ("final","sustained","flow","joint","both"):
        groups=[[x for x in p.values() if key in x.get("flags",{})] for p in panels.values()]
        summary[key]=dict(n=sum(map(len,groups)),selected=sum(x["flags"][key] for g in groups for x in g),
            controls={h:compare([[(x["flags"][key],x["net"][h]) for x in g] for g in groups]) for h in ("10","30","60")})
    return dict(panels=panels,summary=summary)


if __name__=="__main__":
    paths=[next(Path("registry").glob(x+"*")) for x in ("df5e51b9","003b4f00","9d3f5489","86f5df4a","fb7baf7f","94412738",sys.argv[1])]
    plan=dict(files={str(p):digest(p.read_text()) for p in [Path("DEC26-SCREEN.md"),Path("pulse/pressure_stream.py"),Path("pulse/batch_check.py"),Path("pulse/sync_replay.py")]},
              inputs={str(p):digest((p/"result.json").read_text()) for p in paths})
    print(digest(plan))
    out=register("registry",plan,lambda:study(paths))
    for k,v in out["summary"].items():
        print(k,v["n"],v["selected"],v["controls"]["60"])
