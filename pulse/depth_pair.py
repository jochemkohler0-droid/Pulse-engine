"""Single prospective depth feasibility pair."""
import random
import sys
import time
from .breadth_result import D,Path,read,register,digest,json
from .data import get

ROOT=Path("data/depth-dec29")


def rank(bands,page):
    rng=random.Random(29)
    tick={x["market"]:x for x in page["data"]}
    scores={}
    for group in bands:
        for k in group:
            t=tick[k]
            now=page["received"]//10**6
            if not 0<=now-t["timestamp"]<=120000 or min(D(t["open"]),D(t["last"]))<=0:
                raise ValueError("Invalid ticker")
            scores[k]=dict(momentum=str(D(t["last"])/D(t["open"])-1),
                           trade_age_ms=now-t["closeTimestamp"])
    return dict(scores=scores,bands=[dict(members=g,selected=sorted(g,key=lambda k:
                (-D(scores[k]["momentum"]),k))[:3],control=rng.sample(sorted(g),3)) for g in bands])


def capture(stage,bands):
    folder=ROOT/stage
    keys=sorted(k for g in bands for k in g)
    if stage=="exit":
        last=read(ROOT/"entry"/(keys[-1]+".json"))
        if not 6<=(time.time_ns()-last["received"])/3.6e12<=16:
            raise ValueError("Outside window")
    folder.mkdir(parents=True,exist_ok=False)
    out=dict(hashes={})
    def save(name,path):
        start=time.time_ns()
        data=get(path)
        row=dict(path=path,start=start,received=time.time_ns(),data=data)
        out["hashes"][name]=digest(row)
        (folder/(name+".json")).write_text(json.dumps(dict(**row,sha=digest(row))))
        return row
    save("markets","markets")
    if stage=="entry":
        out.update(rank(bands,save("ticker","ticker/24h")))
    for k in keys:
        save(k,k+"/book?depth=100")
    out["last_received"]=read(folder/(keys[-1]+".json"))["received"]
    return out


if __name__=="__main__":
    stage=sys.argv[1]
    if stage not in ("entry","exit"):
        raise ValueError("Invalid stage")
    bands=[b["members"] for b in read(next(Path("registry").glob("14a831c0*/result.json")))["bands"]]
    plan=dict(stage=stage,bands=bands,files={p:digest(Path(p).read_text()) for p in
              ("pulse/depth_pair.py","DEPTH-PAIR.md","pulse/depth.py","pulse/data.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:capture(stage,bands))
