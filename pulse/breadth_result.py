"""Frozen ask-to-bid comparison. Missing exits invalidate portfolio means."""
import json
from decimal import Decimal as D
from pathlib import Path
from statistics import mean
from .breadth import ROOT, digest, register


def quote(entry, book):
    ask=D(entry["ask"])
    if not book:
        return dict(status="missing")
    bid=D(book.get("bid") or "0")
    size=D(book.get("bidSize") or "0")
    later_ask=D(book.get("ask") or "0")
    fields=dict(bid=str(bid),bidSize=str(size),ask=str(later_ask))
    if bid<=0 or size<=0 or (later_ask and later_ask<=bid):
        return dict(**fields,status="invalid")
    if size*ask<250:
        return dict(**fields,status="insufficient")
    gross=bid/ask
    net=(gross*D(".9975")/D("1.0025")-1)*10000
    return dict(**fields,status="complete",gross=float((gross-1)*10000),
                net=float(net),stress=float(net-20))


def summarize(rows,keys):
    valid=[rows[k] for k in keys if rows[k]["status"]=="complete"]
    return dict(n=len(keys),complete=len(valid),positive=sum(x["net"]>0 for x in valid),
                **{k:mean(x[k] for x in valid) if len(valid)==len(keys) else None
                   for k in ("gross","net","stress")})


def evaluate(frozen,book):
    quotes={r["market"]:r for r in book}
    if len(quotes)!=len(book) or len(frozen["bands"])!=2:
        raise ValueError("Duplicate quote or incomplete bands")
    rows={k:quote(v,quotes.get(k)) for k,v in frozen["data"].items()}
    groups={}
    for key in ("selected","members","control"):
        bands=[summarize(rows,b[key]) for b in frozen["bands"]]
        groups[key]=dict(bands=bands,**{metric:mean(b[metric] for b in bands)
            if all(b[metric] is not None for b in bands) else None
            for metric in ("gross","net","stress")})
    return dict(rows=rows,groups=groups)


def read(path):
    return json.loads(path.read_text())


if __name__=="__main__":
    sources=[]
    for prefix in ("14b32ab1","14a831c0","0b324504"):
        p,=Path("registry").glob(prefix+"*")
        if digest(read(p/"plan.json"))!=p.name:
            raise ValueError("Plan mismatch")
        sources.append(p)
    entry,selection,exit_run=sources
    inputs=read(selection/"plan.json")["inputs"]
    for name,sha in inputs.items():
        page=read(ROOT/"entry"/name)
        if digest(page)!=sha or sha!=read(entry/"result.json")[page["path"]]["sha"]:
            raise ValueError("Entry mismatch")
    page=read(ROOT/"exit/book.json")
    if digest(page)!=read(exit_run/"result.json")["ticker/book"]["sha"]:
        raise ValueError("Exit mismatch")
    elapsed=(page["received"]-read(ROOT/"entry/book.json")["received"])/1e9
    if not 21600<=elapsed<=57600:
        raise ValueError("Outside window")
    plan=dict(inputs={p.name:digest(read(p/"result.json")) for p in sources},
              elapsed_seconds=elapsed,code=digest(Path("pulse/breadth_result.py").read_text()))
    print(digest(plan),flush=True)
    result=register("registry",plan,lambda:evaluate(read(selection/"result.json"),page["rows"]))
    print(result["groups"])
    print({k:r["status"] for k,r in result["rows"].items() if r["status"]!="complete"})
