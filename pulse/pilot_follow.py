"""Historical price-only extension of the unsealed December 13 pilot."""
import random
from pathlib import Path
from .capture import MARKETS
from .data import M,collect,digest
from .depth import book,estimate,flow,read
from .mature import endpoints
from .validation import register

PILOT = Path("data/phase3/1797150074167677831")


def follow():
    rules={r["market"]:r for r in read(PILOT,"markets")["data"]}
    assets={}
    eligible=[]
    selected=[]
    for k in MARKETS:
        row=read(PILOT,"0-"+k)
        tape=read(PILOT,"0-"+k+"-flow")
        stamp=row["data"]["timestamp"]
        if tape["received"]>=stamp:
            raise ValueError("Noncausal tape")
        summary=flow(tape)
        bids,asks=book(row,k)
        entry=estimate(asks,bids,250,rules[k])
        if entry["status"]!="complete":
            assets[k]={"error":entry["status"]}
            continue
        if summary["spans_start"] and summary["observed"]>=5:
            eligible.append(k)
            if float(summary["imbalance"])>=.70:
                selected.append(k)
        start=(stamp//(M*10**6)+1)*M
        bars,gaps,key=collect("data/follow",k,start,start+1440*M)
        assets[k]=dict(dataset=key,start=start,observed=len(bars),gaps=len(gaps),
                       entry_ns=stamp,imbalance=float(summary["imbalance"]),
                       latency_ms=(stamp-tape["received"])/1e6,
                       paths=endpoints(bars,start,float(entry["entry_vwap"]),float(entry["units"])))
    return dict(assets=assets,eligible=eligible,selected=selected,
                random=random.Random(7).sample(eligible,len(selected)))


if __name__=="__main__":
    plan=dict(panel=PILOT.name,inputs={p.name:digest(p.read_text()) for p in PILOT.glob("*.json")},
              sources={p:digest(Path(p).read_text()) for p in (
                  "DEC22-PLAN.md","STREAM.md","pulse/pilot_follow.py","pulse/mature.py",
                  "pulse/data.py","pulse/depth.py")})
    print(digest(plan),flush=True)
    register("registry",plan,follow)
