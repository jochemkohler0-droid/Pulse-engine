from .breadth_result import read,ROOT,Path,digest,register
from .data import collect,M


def audit(frozen,start,end):
    results={}
    for b in frozen["bands"]:
        for k in b["selected"]:
            bars,_,sha=collect(ROOT/"paths",k,start,end)
            price=float(frozen["data"][k]["ask"])
            r=results[k]=dict(count=len(bars),missing=(end-start)//M-len(bars),sha=sha)
            if bars:
                r.update(first=bars[min(bars)],last=bars[max(bars)],
                         observed_high_bp=(max(v.high for v in bars.values())/price-1)*10000,
                         observed_low_bp=(min(v.low for v in bars.values())/price-1)*10000)
    return results


if __name__=="__main__":
    start=(read(ROOT/"entry/book.json")["received"]//(10**6*M)+1)*M
    end=read(ROOT/"exit/book.json")["received"]//(10**6*M)*M
    frozen=read(next(Path("registry").glob("14a831c0*/result.json")))
    plan=dict(start=start,end=end,frozen=digest(frozen),files={p:digest(Path(p).read_text()) for p in
              ("pulse/data.py","pulse/breadth_path.py","DEC29-PATH.md")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:audit(frozen,start,end))
