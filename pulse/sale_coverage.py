"""Verify and summarize the four fixed delayed stream studies."""
import json
from pathlib import Path
from statistics import mean
from decimal import Decimal
from .data import digest
from .stream_exit import FILES, ASSETS, window, inspect
from .validation import register


def read(p):
    return json.loads(p.read_text())


def summarize(rows):
    prices=[x for x in rows if "proxy_bp" in x]
    return dict(windows=len(rows),prices=len(prices),wins=sum(x["proxy_bp"]>0 for x in prices),
                supported=sum(x["capacity"] for x in rows),
                **{k:mean(x[k] for x in prices) if prices else None
                   for k in ("gross_bp","proxy_bp","stress_bp")})


def audit(paths):
    seen=set()
    rows=[]
    for name,p in zip(FILES,paths,strict=True):
        spec=read(p/"plan.json")
        source=Path("registry")/spec["source"]
        if digest(spec)!=p.name or read(source/"plan.json")["file"]!=name+".jsonl":
            raise ValueError("Session mismatch")
        if digest((source/"result.json").read_text())!=spec["result"]:
            raise ValueError("Entry changed")
        entries=read(source/"result.json")
        result=read(p/"result.json")
        for k in ASSETS:
            fill=entries[k]["outcomes"]["10"]
            units=Decimal(fill["units"])
            for n in (5,15,30,60,240,1440):
                record=result["data"][k][str(n)]
                tape=read(Path("data/stream_exit")/name/f"{k}-{n}.json")
                start,end=window(spec["entry_ns"],n)
                data=tape["rows"]
                if tape["path"]!=f"{k}/trades?start={start}&end={end}&limit=1000" or digest(data)!=record["sha"]:
                    raise ValueError("Tape mismatch")
                verified=inspect(data,start,units,Decimal(fill["entry_vwap"]))
                if any(record[key]!=v for key,v in verified.items()):
                    raise ValueError("Exit mismatch")
                ids={(k,x["id"]) for x in data}
                if ids & seen:
                    raise ValueError("Overlapping trades")
                seen.update(ids)
                coverage=Decimal(record.get("sell_units","0"))/(100*units)
                rows.append(dict(**record,minutes=n,asset=k,session=name,fraction=float(coverage)))
    return dict(total=summarize(rows),trades=len(seen),sales=sum(x["sales"] for x in rows),
                best=max(rows,key=lambda x:x["fraction"]),
                by_minutes={h:summarize([x for x in rows if x["minutes"]==h])
                            for h in sorted({x["minutes"] for x in rows})})


if __name__=="__main__":
    paths=[]
    for prefix in ("5b965e6c","306cc13d","55ab8e8c","bdff8b7e"):
        p,=Path("registry").glob(prefix+"*")
        paths.append(p)
    plan=dict(inputs={p.name:digest((p/"result.json").read_text()) for p in paths},
              code={f:digest(Path(f).read_text()) for f in
                    ("DEC27-PLAN.md","pulse/sale_coverage.py","pulse/stream_exit.py","pulse/exit_audit.py")})
    print(digest(plan))
    print(register("registry",plan,lambda:audit(paths)))
