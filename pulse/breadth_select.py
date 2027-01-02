"""Freeze eligible bands before the follow-up."""
import random
from decimal import Decimal as D
from .breadth import ROOT,digest,json,Path,register


def select():
    receipt=json.loads((ROOT/"entry/24h.json").read_text())["received"]//10**6
    def read(name):
        rows=json.loads((ROOT/"entry"/(name+".json")).read_text())["rows"]
        out={x["market"]:x for x in rows}
        if len(out)!=len(rows):
            raise ValueError("Duplicate")
        return out
    m,t,q=map(read,("markets","24h","book"))
    eligible={}
    for k,r in m.items():
        if k=="ICNT-EUR" or r["quote"]!="EUR" or r["feeCategory"]!="A" or r["status"]!="trading" or k not in t or k not in q:
            continue
        a,b=t[k],q[k]
        if not 0<=receipt-a["timestamp"]<=120000:
            continue
        op,last,vol,bid,ask,size,bs=[D(x or "0") for x in
            (a["open"],a["last"],a["volumeQuote"],b["bid"],b["ask"],b["askSize"],b["bidSize"])]
        if min(op,last,vol,bid,size,bs)>0 and bid<ask and ask*size>=250:
            eligible[k]=dict(turnover=str(vol),momentum=str(last/op-1),ask=str(ask),
                             bid=str(bid),size=str(size),last_age_ms=receipt-a["closeTimestamp"])
    keys=sorted(eligible,key=lambda k:(-D(eligible[k]["turnover"]),k))[:30]
    bands=[]
    rng=random.Random(7)
    if len(keys)>=20:
        for g in (keys[:len(keys)//2],keys[len(keys)//2:]):
            bands.append(dict(members=g,selected=sorted(g,key=lambda k:(-D(eligible[k]["momentum"]),k))[:3],
                              control=rng.sample(sorted(g),3)))
    return dict(n=len(eligible),bands=bands,data={k:eligible[k] for k in keys},
                missing_tickers=sorted(set(m)-set(t)),missing_books=sorted(set(m)-set(q)))


if __name__=="__main__":
    plan=dict(inputs={p.name:digest(json.loads(p.read_text())) for p in (ROOT/"entry").glob("*.json")},
              source=digest(Path("pulse/breadth_select.py").read_text()),spec=digest(Path("BREADTH.md").read_text()))
    print(digest(plan))
    result=register("registry",plan,select)
    print(result["n"],result["bands"])
