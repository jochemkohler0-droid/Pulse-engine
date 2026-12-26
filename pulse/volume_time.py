"""Offline diagnostic of when cumulative executed sell volume clears a threshold."""
import json
from decimal import Decimal as D
from pathlib import Path

from .data import digest
from .depth import read, book, estimate
from .extension import ASSETS
from .mature import DURATIONS
from .validation import register


def benchmark(rows,left,required,entry):
    if len(rows)>=1000 or required<=0 or entry<=0:
        raise ValueError("Invalid inputs or censored sample")
    unique={}
    for row in rows:
        if not left<=row["timestamp"]<left+60000 or unique.setdefault(row["id"],row)!=row:
            raise ValueError("Bad timestamp or conflicting trade")
    units=value=D(0)
    for x in sorted(unique.values(),key=lambda x:(x["timestamp"],x["id"])):
        if x["side"]!="sell":
            continue
        size=min(required-units,D(x["amount"])/100)
        units+=size
        value+=size*D(x["price"])
        if units==required:
            ratio=value/(units*entry)
            return dict(coverage=1,ms=x["timestamp"]-left,
                        gross_bp=float((ratio-1)*10000),
                        net_bp=float((ratio*D(".9985")*D(".9975")/D("1.0025")-1)*10000),
                        stress_bp=float((ratio*D(".996")*D(".9975")/D("1.0025")-1)*10000))
    return dict(coverage=float(units/required))


def audit(panel,folder):
    rules={r["market"]:r for r in read(panel,"markets")["data"]}
    results={}
    for k in ASSETS:
        row=read(panel,k+"-0")
        bids,asks=book(row,k)
        fill=estimate(asks,bids,250,rules[k])
        if fill["status"]!="complete":
            raise ValueError("Unsupported entry")
        for n in DURATIONS:
            key=f"{k}-{n}"
            page=json.loads((folder/(key+".json")).read_text())
            left=row["data"]["timestamp"]//10**6+1+n*60000
            if page["path"]!=f"{k}/trades?start={left}&end={left+59999}&limit=1000":
                raise ValueError("Wrong tape")
            results[key]=benchmark(page["rows"],left,fill["units"],fill["entry_vwap"])
    return results


if __name__=="__main__":
    folder=Path("data/exit_audit/1797864416013669347")
    panel=Path("data/extension")/folder.name
    plan=dict(spec=digest(Path("DEC22-LATE-PLAN.md").read_text()),
              code=digest(Path(__file__).read_text()),
              inputs={str(p):digest(p.read_text()) for root in (folder,panel)
                      for p in root.glob("*.json")})
    print(digest(plan))
    result=register("registry",plan,lambda:audit(panel,folder))
    print({k:v for k,v in result.items() if "ms" in v})
