"""Matched public stream execution delay sensitivity."""
import hashlib
import json
import sys
from pathlib import Path
from .sync_replay import replay, ASSETS
from .data import digest
from .validation import register

PRIOR=("df5e51b9","003b4f00","9d3f5489","86f5df4a","fb7baf7f","94412738","fd231b89","4cf951e0")


def paired(paths):
    results={}
    for p in paths:
        spec=json.loads((p/"plan.json").read_text())
        raw=(Path("data/ws")/spec["file"]).read_bytes()
        if digest(spec)!=p.name or hashlib.sha256(raw).hexdigest()!=spec["sha"]:
            raise ValueError("Input changed")
        messages=[json.loads(line) for line in raw.splitlines()]
        base=json.loads((p/"result.json").read_text())
        rows=results[p.name]={}
        for k in ASSETS:
            if "rejected" in base[k]:
                rows[k]=base[k]
                continue
            rule=spec["rules"][k]
            fast=replay(messages,k,rule)
            if json.loads(json.dumps(fast,default=str))!=base[k]:
                raise ValueError("Baseline changed")
            try:
                slow=replay(messages,k,rule,delay_ms=1000)
            except (ValueError,ArithmeticError,KeyError) as e:
                rows[k]=dict(rejected=str(e))
                continue
            if any(fast[key]!=slow[key] for key in ("trade_count","buy_eur","sell_eur","linked","added","removed")):
                raise ValueError("Decision changed")
            rows[k]={}
            for h,a in fast["outcomes"].items():
                b=slow["outcomes"][h]
                if a["status"]==b["status"]=="complete":
                    rows[k][h]=dict(base=float(a["net_bp"]),slow=float(b["net_bp"]),
                                   delta=float(b["net_bp"]-a["net_bp"]))
                else:
                    rows[k][h]=dict(status=[a["status"],b["status"]])
    return results


if __name__=="__main__":
    paths=[]
    for key in (*PRIOR,sys.argv[1]):
        p,=Path("registry").glob(key+"*")
        paths.append(p)
    plan=dict(inputs={p.name:digest((p/"result.json").read_text()) for p in paths},
              sources={f:digest(Path(f).read_text()) for f in
                       ("DEC27-LATENCY.md","pulse/delay_check.py","pulse/sync_replay.py","pulse/depth.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:paired(paths))
