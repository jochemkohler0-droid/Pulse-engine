"""Bounded entry and exit collection on existing research runs only."""
import sys
from pathlib import Path
from . import depth_pair as pair, depth_result as result
from .depth_pair import read, register, digest


def specification(period,stage):
    if period not in (1,2,3) or stage not in ("entry","exit","evaluate"):
        raise ValueError("Outside plan")
    bands=[b["members"] for b in read(next(Path("registry").glob("14a831c0*/result.json")))["bands"]]
    return dict(study="four-slot",period=period,stage=stage,bands=bands,
                files={p:digest(Path(p).read_text()) for p in
                       ("pulse/four_slot.py","FOUR-SLOT.md","pulse/depth_pair.py","DEPTH-PAIR.md",
                        "pulse/depth.py","pulse/data.py","pulse/depth_result.py","pulse/breadth_result.py")})


def main(period,stage):
    plan=specification(period,stage)
    pair.ROOT=result.ROOT=Path("data")/f"four-slot-{period}"
    def source(leg):
        p=Path("registry")/digest(specification(period,leg))
        if not (p/"result.json").exists():
            raise ValueError("Missing capture")
        return p
    if stage=="evaluate":
        a,b=source("entry"),source("exit")
        plan["inputs"]={p.name:digest(read(p/"result.json")) for p in (a,b)}
        run=lambda:result.evaluate(a,b)
    else:
        if stage=="exit":
            result.load_stage(source("entry"))
        run=lambda:pair.capture(stage,plan["bands"])
    print(digest(plan),flush=True)
    register("registry",plan,run)


if __name__=="__main__":
    main(int(sys.argv[1]),sys.argv[2])
