from .depth_result import read,Path,ROOT,register,digest,mean
from .data import collect,M


def audit(rows,keys):
    path={}
    for k in keys:
        r=rows[k]
        start=(r["entry_ns"]//(10**6*M)+1)*M
        end=r["exit_ns"]//(10**6*M)*M
        bars,_,key=collect(ROOT/"path",k,start,end)
        price=float(r["entry"])
        path[k]=dict(count=len(bars),missing=(end-start)//M-len(bars),sha=key,
                     first=bars[min(bars)],last=bars[max(bars)],
                     high_pct=100*(max(b.high for b in bars.values())/price-1),
                     low_pct=100*(min(b.low for b in bars.values())/price-1))
    return dict(paths=path,leave_one_out={k:mean(rows[j]["net"] for j in keys if k!=j) for k in keys})


if __name__=="__main__":
    rows=read(next(Path("registry").glob("48395d91*/result.json")))["rows"]
    keys=[k for g in read(next(Path("registry").glob("f94ee5f0*/result.json")))["bands"] for k in g["selected"]]
    plan=dict(rows=digest(rows),keys=keys,files={f:digest(Path(f).read_text()) for f in
              ("DEPTH-PATH.md","pulse/depth_path.py","pulse/data.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:audit(rows,keys))
