"""One bounded public cross-section pair."""
import json
import sys
import time
from pathlib import Path
from .data import digest, get
from .validation import register

ROOT=Path("data/breadth-dec28")


def capture(stage):
    if stage=="exit":
        base=json.loads((ROOT/"entry"/"book.json").read_text())
        if not 6 <= (time.time_ns()-base["received"])/3.6e12 <= 16:
            raise ValueError("Outside frozen window")
    folder=ROOT/stage
    folder.mkdir(parents=True,exist_ok=False)
    result={}
    for path in (["markets","ticker/24h","ticker/book"] if stage=="entry" else ["ticker/book"]):
        start=time.time_ns()
        rows=get(path)
        record=dict(start=start,received=time.time_ns(),rows=rows,path=path)
        (folder/(path.split("/")[-1]+".json")).write_text(json.dumps(record))
        result[path]=dict(sha=digest(record),count=len(rows),start=start,received=record["received"])
    return result


if __name__=="__main__":
    stage=sys.argv[1]
    if stage not in ("entry","exit"):
        raise ValueError("Unknown stage")
    plan=dict(stage=stage,protocol=digest(Path("BREADTH.md").read_text()),
              source=digest(Path("pulse/breadth.py").read_text()))
    print(digest(plan),flush=True)
    print(register("registry",plan,lambda:capture(stage)))
