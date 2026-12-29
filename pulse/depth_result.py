"""Frozen cross-section, individual exchange timestamps and displayed fills."""
from statistics import mean
from .depth_pair import ROOT, Path, read, D, digest, register, rank
from .depth import book, estimate
from .breadth_result import summarize


def load_stage(p):
    spec=read(p/"plan.json")
    if digest(spec)!=p.name or any(digest(Path(k).read_text())!=v for k,v in spec["files"].items()):
        raise ValueError("Specification mismatch")
    result=read(p/"result.json")
    pages={}
    for k,sha in result["hashes"].items():
        page=read(ROOT/spec["stage"]/(k+".json"))
        if page.pop("sha")!=sha or digest(page)!=sha:
            raise ValueError("Page mismatch")
        pages[k]=page
    if spec["stage"]=="entry":
        if rank(spec["bands"],pages["ticker"])["bands"]!=result["bands"]:
            raise ValueError("Selection changed")
    return pages,{x["market"]:x for x in pages["markets"]["data"]}


def compare(k,entry,exit_book,r,s):
    elapsed=(exit_book["data"]["timestamp"]-entry["data"]["timestamp"])/1e9
    if not 21600<=elapsed<=57600:
        return dict(status="outside",seconds=elapsed)
    for rule in (r,s):
        if rule["status"]!="trading" or rule["feeCategory"]!="A" or rule["quote"]!="EUR":
            return dict(status="rules")
    if any(r[field]!=s[field] for field in ("quantityDecimals","notionalDecimals","tickSize")):
        return dict(status="precision")
    bid,asks=book(entry,k)
    bids,ask=book(exit_book,k)
    if any(p%D(r["tickSize"]) for p,q in asks+bids):
        return dict(status="tick")
    full=estimate(asks,bids,250,r)
    top=estimate(asks[:1],bids[:1],250,r)
    row=dict(seconds=elapsed,status=full["status"],top=top["status"],
             entry_ns=entry["data"]["timestamp"],exit_ns=exit_book["data"]["timestamp"],
             entry_spread=float((asks[0][0]/bid[0][0]-1)*10000),
             exit_spread=float((ask[0][0]/bids[0][0]-1)*10000))
    if full["status"]!="complete":
        return row
    units=full["units"]
    for rule,price in ((r,full["entry_vwap"]),(s,full["exit_vwap"])):
        for field,value in (("BaseAsset",units),("QuoteAsset",units*price)):
            if not D(rule["minOrderIn"+field])<=value<=D(rule["maxOrderIn"+field]):
                return dict(row,status="limits")
    net=float(full["net_bp"])
    row.update(gross=float(full["gross_bp"]),net=net,stress=net-20,units=str(units),
               entry=str(full["entry_vwap"]),exit=str(full["exit_vwap"]),
               buy_walk=float((full["entry_vwap"]/asks[0][0]-1)*10000),
               sell_walk=float((1-full["exit_vwap"]/bids[0][0])*10000))
    return row


def evaluate(a,b):
    entry,r=load_stage(a)
    exit_books,s=load_stage(b)
    frozen=read(a/"result.json")
    rows={}
    for k in frozen["scores"]:
        try:
            if entry[k]["start"]<entry["ticker"]["received"]:
                raise ValueError("Premature entry")
            rows[k]=compare(k,entry[k],exit_books[k],r[k],s[k])
        except (KeyError,ValueError,ArithmeticError) as e:
            rows[k]=dict(status="rejected",reason=str(e))
    groups={}
    for key in ("selected","members","control"):
        bands=[summarize(rows,g[key]) for g in frozen["bands"]]
        groups[key]=dict(bands=bands,**{m:mean(x[m] for x in bands) if all(x[m] is not None for x in bands)
                                       else None for m in ("gross","net","stress")})
    return dict(groups=groups,rows=rows)


if __name__=="__main__":
    a,b=[next(Path("registry").glob(k+"*")) for k in ("f94ee5f0","4a4fcf37")]
    plan=dict(inputs={p.name:digest(read(p/"result.json")) for p in (a,b)},
              files={f:digest(Path(f).read_text()) for f in ("pulse/depth_result.py","pulse/breadth_result.py")})
    print(digest(plan),flush=True)
    print(register("registry",plan,lambda:evaluate(a,b))["groups"])
