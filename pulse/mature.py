"""Offline price follow-up after the full day has passed, with bounded public fetch."""
import json
import random
import sys
import time
from pathlib import Path
from .data import collect, digest, M
from .depth import read, book, estimate
from .extension import ASSETS
from .flow_study import features
from .validation import register

PANELS = ("1797824804833948633","1797864416013669347","1797904005464030665","1797943601170585196","1797983188473088770")
DURATIONS = (15,30,60,240,1440)


def endpoints(bars,start,price,qty):
    results = {}
    for n in DURATIONS:
        path = [bars.get(start+i*M) for i in range(n)]
        b = path[-1]
        result = dict(missing=path.count(None))
        if b is not None:
            ratio = b.close/price
            result.update(gross_bp=10000*(ratio-1),capacity=b.volume*.01>=qty,
                          net_proxy_bp=10000*(ratio*.9985*.9975/1.0025-1),
                          stress_bp=10000*(ratio*.996*.9975/1.0025-1))
        if all(path):
            result.update(mfe_bp=max(0,10000*(max(x.high for x in path)/price-1)),
                          mae_bp=min(0,10000*(min(x.low for x in path)/price-1)))
        results[n]=result
    return results


def follow(folder,now):
    if folder.name not in PANELS:
        raise ValueError("Panel outside plan")
    rows={k:read(folder,k+"-0") for k in ASSETS}
    if max(r["data"]["timestamp"] for r in rows.values())/1e6+1442*M>now:
        raise ValueError("Panel not mature")
    rules={r["market"]:r for r in read(folder,"markets")["data"]}
    report={}
    for k,row in rows.items():
        stamp=row["data"]["timestamp"]
        start=(stamp//(M*10**6)+1)*M
        bids,asks=book(row,k)
        fill=estimate(asks,bids,250,rules[k])
        if fill["status"]!="complete":
            report[k]=dict(error=fill["status"])
            continue
        bars,_,key=collect("data/follow",k,start,start+1440*M)
        report[k]=dict(dataset=key,offset_seconds=(start-stamp/1e6)/1000,
                       flags={m:features(folder,k,m)["flags"] for m in (1,5)},
                       paths=endpoints(bars,start,float(fill["entry_vwap"]),float(fill["units"])))
    controls={}
    for m in (1,5):
        pool=[k for k in report if report[k].get("flags",{}).get(m)]
        controls[m]={}
        for flag in sorted({f for k in pool for f in report[k]["flags"][m]}):
            selected=[k for k in pool if report[k]["flags"][m][flag]]
            controls[m][flag]=dict(selected=selected,random=random.Random(7).sample(pool,len(selected)))
    return dict(assets=report,controls=controls)


if __name__=="__main__":
    folder=Path("data/extension")/str(int(sys.argv[1]))
    now=int(time.time()*1000)
    if folder.name not in PANELS or now<int(folder.name)/1e6+1448*M:
        raise ValueError("Outside collection window")
    plan=dict(panel=folder.name,protocol=digest(Path("STREAM.md").read_text()),
              code=digest(Path(__file__).read_text()),
              inputs={p.name:digest(p.read_text()) for p in folder.glob("*.json")})
    print(digest(plan))
    register("registry",plan,lambda:follow(folder,now))
