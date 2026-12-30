"""Post hoc, conditional on observed returns. Not a population test."""
from itertools import combinations,product
from statistics import mean
from .depth_result import read,Path,register,digest


def diagnostic(groups,rows,exclude=None):
    arms=[]
    picked=[]
    for g in groups:
        pool=[k for k in g["members"] if k!=exclude and rows[k]["status"]=="complete"]
        chosen=[k for k in g["selected"] if k!=exclude]
        if not set(chosen)<=set(pool) or not chosen:
            return dict(status="unresolved")
        value=lambda keys:sum(round(rows[k]["net"]*1000) for k in keys)
        arms.append([value(c) for c in combinations(pool,len(chosen))])
        picked.extend(chosen)
    actual=value(picked)
    count=tail=0
    for a,b in product(*arms):
        count+=1
        tail+=a+b>=actual
    return dict(n=len(picked),net_bp=actual/1000/len(picked),
                benchmark_bp=sum(map(mean,arms))/1000/len(picked),
                allocations=count,at_least_as_high=tail)


if __name__=="__main__":
    frozen=read(next(Path("registry").glob("bbe1f56c*/result.json")))["bands"]
    rows=read(next(Path("registry").glob("07e60014*/result.json")))["rows"]
    plan=dict(post_hoc=True,bands=frozen,inputs=digest(rows),source=digest(Path("pulse/conditional_rank.py").read_text()))
    print(digest(plan))
    print(register("registry",plan,lambda:{k:diagnostic(frozen,rows,k) for k in ("BANANA-EUR","none")}))
