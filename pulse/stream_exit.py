"""Retrospective sale volume diagnostics on fixed public stream entries."""
import hashlib
import json
import random
import sys
import time
from decimal import Decimal as D
from pathlib import Path

from .data import digest, get
from .exit_audit import inspect
from .extension import ASSETS
from .validation import register

FILES = ("1798062385541017794", "1798260375527331131",
         "1798299984671544815", "1798339565495974177")


def window(entry_ns, minutes):
    start = entry_ns // 10**6 + minutes*60000 + 1
    return start, start+59999


def run(name, entry, records):
    root = Path("data/stream_exit")/name
    root.mkdir(parents=True, exist_ok=False)
    output, eligible, selected = {}, [], []
    for k in ASSETS:
        r = records[k]
        if "rejected" in r:
            output[k] = r
            continue
        buy, sell = D(r["buy_eur"]), D(r["sell_eur"])
        if r["trade_count"]>=5 and buy+sell>0:
            eligible.append(k)
            if (buy-sell)/(buy+sell)>=D(".7"):
                selected.append(k)
        fill = r["outcomes"]["10"]
        if fill["status"]!="complete":
            output[k] = dict(error="Unverified entry")
            continue
        output[k] = {}
        for n in (5,15,30,60,240,1440):
            start,end = window(entry,n)
            path = f"{k}/trades?start={start}&end={end}&limit=1000"
            rows = get(path)
            (root/f"{k}-{n}.json").write_text(json.dumps(dict(path=path,rows=rows)))
            result = inspect(rows,start,D(fill["units"]),D(fill["entry_vwap"]))
            if "gross_bp" in result:
                result["stress_bp"] = (10000+result["proxy_bp"])*.996/.9985-10000
            output[k][n] = dict(sha=digest(rows),**result)
    return dict(data=output,eligible=eligible,selected=selected,
                random=random.Random(7).sample(eligible,len(selected)))


if __name__=="__main__":
    name=sys.argv[1]
    if name not in FILES:
        raise ValueError("Unregistered session")
    raw=(Path("data/ws")/(name+".jsonl")).read_bytes()
    source,=[p.parent for p in Path("registry").glob("*/plan.json")
             if json.loads(p.read_text()).get("file")==name+".jsonl"]
    spec=json.loads((source/"plan.json").read_text())
    if digest(spec)!=source.name or hashlib.sha256(raw).hexdigest()!=spec["sha"]:
        raise ValueError("Source changed")
    entry=json.loads(raw.splitlines()[0])["received"]+75_250_000_000
    if time.time_ns()<entry+1448*60*10**9:
        raise ValueError("Not mature")
    result=(source/"result.json").read_text()
    plan=dict(source=source.name,entry_ns=entry,result=digest(result),
              files={p:digest(Path(p).read_text()) for p in
                     ("DEC27-PLAN.md","EXIT-AUDIT.md","pulse/stream_exit.py","pulse/exit_audit.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:run(name,entry,json.loads(result)))
