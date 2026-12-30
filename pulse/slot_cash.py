"""Cash accounting for the preregistered four-slot study."""
import sys
from decimal import Decimal as D
from pathlib import Path
from .depth import FEE
from .four_slot import specification, read, digest, register
from . import depth_result


def position(row):
    if row["status"]!="complete":
        return dict(status=row["status"])
    qty=D(row["units"])
    cost,proceeds=qty*D(row["entry"]),qty*D(row["exit"])
    paid=cost*(1+FEE)
    if not D("249.75")<=paid<=D("250.000000000000000001") or min(qty,proceeds)<=0:
        raise ValueError("Invalid allocation")
    residual=max(D(0),250-paid)
    net=proceeds*(1-FEE)-paid
    return dict(status="complete",cash=residual,gross=proceeds-cost,
                net=net,fees=FEE*(cost+proceeds),stress=net-D(".002")*paid)


def basket(positions,keys):
    if len(keys)!=4 or len(set(keys))!=4:
        raise ValueError("Expected four distinct assets")
    missing=[k for k in keys if positions[k]["status"]!="complete"]
    out=dict(keys=keys,missing=missing)
    if not missing:
        for field in ("gross","net","fees","stress","cash"):
            out[field]=sum(positions[k][field] for k in keys)
        out["ending"]=1000+out["net"]
        out["wins"]=sum(positions[k]["net"]>0 for k in keys)
        out["omit_to_cash"]={k:out["net"]-positions[k]["net"] for k in keys}
    return out


def ledger(rows,bands):
    positions={k:position(r) for k,r in rows.items()}
    arms={arm:basket(positions,[k for g in bands for k in g[arm][:2]])
          for arm in ("selected","control")}
    if all(not v["missing"] for v in arms.values()):
        arms["excess"]=arms["selected"]["net"]-arms["control"]["net"]
    arms["positions"]=positions
    arms["cash_change"]=0
    arms["band_mean_eur_per_slot"]=[]
    for g in bands:
        pool=[positions[k] for k in g["members"]]
        arms["band_mean_eur_per_slot"].append(sum(x["net"] for x in pool)/len(pool)
            if all(x["status"]=="complete" for x in pool) else None)
    arms["btc_slot"]=positions["BTC-EUR"]
    return arms


def sources(period):
    a,b=[Path("registry")/digest(specification(period,leg)) for leg in ("entry","exit")]
    plan=specification(period,"evaluate")
    plan["inputs"]={p.name:digest(read(p/"result.json")) for p in (a,b)}
    return a,b,Path("registry")/digest(plan)


def compute(period):
    import json
    a,b,c=sources(period)
    depth_result.ROOT=Path("data")/f"four-slot-{period}"
    if depth_result.evaluate(a,b)!=read(c/"result.json"):
        raise ValueError("Changed quote replay")
    result=ledger(read(c/"result.json")["rows"],read(a/"result.json")["bands"])
    return json.loads(json.dumps(result,default=str))


if __name__=="__main__":
    period=int(sys.argv[1])
    plan=dict(period=period,inputs={p.name:digest(read(p/"result.json")) for p in sources(period)},
              accounting=digest(Path("pulse/slot_cash.py").read_text()))
    print(digest(plan),flush=True)
    register("registry",plan,lambda:compute(period))
