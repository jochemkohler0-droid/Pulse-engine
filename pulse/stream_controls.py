"""Descriptive allocation and date sensitivity for ten public replays."""
import json
import sys
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path
from statistics import mean

from .data import digest
from .delay_check import PRIOR
from .pressure_stream import study
from .validation import register


def sensitivity(groups):
    observed, choices = [], []
    for date, pairs in groups:
        chosen = [v for flag,v in pairs if flag]
        if not 0 < len(chosen) < len(pairs):
            continue
        values = [v for _,v in pairs]
        base = mean(values)
        observed.append((date,mean(chosen)-base))
        choices.append([mean(c)-base for c in combinations(values,len(chosen))])
    if not observed:
        return dict(sessions=0)
    effect = mean(v for _,v in observed)
    dates = sorted({d for d,_ in observed})
    omitted = {d:mean(v for date,v in observed if date!=d)
               for d in dates if len(dates)>1}
    count = tail = 0
    for sample in product(*choices):
        count += 1
        tail += sum(sample)/len(sample) >= effect-1e-9
    return dict(sessions=len(observed),dates=dates,excess=effect,omit=omitted,
                allocations=count,tail=tail,adjusted=min(1,15*tail/count))


def evaluate(paths):
    result = study(paths)
    dates = {}
    for p in paths:
        spec = json.loads((p/"plan.json").read_text())
        if digest(spec)!=p.name:
            raise ValueError("Changed plan")
        dates[p.name] = datetime.fromtimestamp(int(Path(spec["file"]).stem)//10**9,
                                               timezone.utc).date().isoformat()
    for key,rule in result["summary"].items():
        for h,control in rule["controls"].items():
            groups = [(dates[name],[(v["flags"][key],v["net"][h]) for v in panel.values()
                                    if key in v.get("flags",{})])
                      for name,panel in result["panels"].items()]
            audit = sensitivity(groups)
            if audit["sessions"]!=control["clusters"]:
                raise ValueError("Control mismatch")
            control["sensitivity"] = audit
    return result


if __name__=="__main__":
    paths=[]
    for key in (*PRIOR,"5396bf93",sys.argv[1]):
        p,=Path("registry").glob(key+"*")
        paths.append(p)
    if len(set(paths))!=10:
        raise ValueError("Repeated session")
    plan=dict(inputs={p.name:digest((p/"result.json").read_text()) for p in paths},
              sources={f:digest(Path(f).read_text()) for f in
                       ("DEC28-PLAN.md","DEC26-SCREEN.md","pulse/stream_controls.py",
                        "pulse/batch_check.py","pulse/pressure_stream.py","pulse/sync_replay.py")})
    print(digest(plan),flush=True)
    register("registry",plan,lambda:evaluate(paths))
