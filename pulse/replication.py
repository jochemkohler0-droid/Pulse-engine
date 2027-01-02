"""One separate prospective repeat with frozen depth-pair methods."""
import sys
from pathlib import Path
from . import depth_pair as pair, depth_result as result
from .depth_pair import read, register, digest


def main(stage):
    if stage not in ("entry","exit","evaluate"):
        raise ValueError("Unknown stage")
    pair.ROOT=result.ROOT=Path("data/depth-replica-dec29")
    bands=[b["members"] for b in read(next(Path("registry").glob("14a831c0*/result.json")))["bands"]]
    plan=dict(study="replica-dec29",stage=stage,bands=bands,files={p:digest(Path(p).read_text()) for p in
              ("pulse/replication.py","REPLICATION.md","pulse/depth_pair.py","DEPTH-PAIR.md",
               "pulse/depth.py","pulse/data.py","pulse/depth_result.py","pulse/breadth_result.py")})
    if stage=="evaluate":
        def source(leg):
            p=Path("registry")/digest(dict(plan,stage=leg))
            if not (p/"result.json").exists():
                raise ValueError("Missing capture")
            return p
        a,b=source("entry"),source("exit")
        plan["inputs"]={p.name:digest(read(p/"result.json")) for p in (a,b)}
        run=lambda:result.evaluate(a,b)
    else:
        run=lambda:pair.capture(stage,bands)
    print(digest(plan),flush=True)
    register("registry",plan,run)


if __name__=="__main__":
    main(sys.argv[1])
