"""Offline-only H-MOM registration and prior development coverage."""
import hashlib
import json
from pathlib import Path
from .data import digest,collect,M
from .sample import DAY,START,SYMBOLS,ROOT
from .validation import register


def panel(markets):
    names={r["market"] for r in markets if r["status"]=="trading" and
           r["quote"]=="EUR" and r["feeCategory"]=="A"}
    core=["BTC-EUR","ETH-EUR","BANANA-EUR"]
    rest=sorted(names-set(core)-{"ICNT-EUR"},key=lambda x:
                hashlib.sha256(("hmom90-31|"+x).encode()).hexdigest())
    if not set(core)<=names or len(rest)<57:
        raise ValueError("Snapshot insufficient")
    return core+rest[:57]


def coverage():
    result={}
    if START!=1788220800000 or DAY!=86400000:
        raise ValueError("Unverified dates")
    for symbol in SYMBOLS:
        k=symbol+"-EUR"
        counts=[]
        keys=[]
        for day in range(1,8):
            left=START+day*DAY
            bars,_,key=collect(ROOT,k,left,left+DAY,fetch=None)
            keys.append(key)
            for h in range(24):
                counts.append(sum(left+h*60*M<=t<left+(h+1)*60*M and b.volume>0
                                  for t,b in bars.items()))
        result[k]=dict(hashes=keys,positive_minutes=sum(counts),
                       hours_with_print=sum(n>0 for n in counts),
                       full_hours=counts.count(60))
    return result


if __name__=="__main__":
    snapshot=json.loads(Path("data/four-slot-2/entry/markets.json").read_text())
    sha=snapshot.pop("sha")
    p=next(Path("registry").glob("5f1b73ef*/result.json"))
    if digest(snapshot)!=sha or json.loads(p.read_text())["hashes"]["markets"]!=sha:
        raise ValueError("Metadata changed")
    plan=dict(study="H-MOM-0",status="blocked-pending-legacy-boundaries",
              revision="8d15cefcd951019da09834b449208ae066c9be8b",
              snapshot=sha,received=snapshot["received"],survivors=panel(snapshot["data"]),
              files={f:digest(Path(f).read_text()) for f in ("HMOM90.md","PROTOCOL.md",
                     "pulse/hmom_preflight.py","pulse/sample.py","pulse/data.py")})
    print(digest(plan),flush=True)
    register("registry",plan,coverage)
