"""Resume four pre-data sandbox denials once under their original plans."""
import json
import time
from pathlib import Path
from . import mature, exit_audit
from .data import digest
from .validation import register

if __name__ == "__main__":
    for prefix in ("a0488895","ed011747","cd629abc","2560a8e6"):
        old, = Path("registry").glob(prefix+"*")
        spec = json.loads((old/"plan.json").read_text())
        if digest(spec)!=old.name or json.loads((old/"failed.json").read_text())["error"]!="<urlopen error [Errno 1] Operation not permitted>":
            raise ValueError("Unexpected failure")
        module = mature if "panel" in spec else exit_audit
        folder = Path("data/extension")/(spec.get("panel") or spec["source"])
        if digest(Path(module.__file__).read_text())!=spec["code"] or spec["inputs"]!={p.name:digest(p.read_text()) for p in folder.glob("*.json")}:
            raise ValueError("Inputs changed")
        plan = dict(retry_of=old.name, reason="Network permission restored",spec=spec)
        print(digest(plan),flush=True)
        register("registry",plan,lambda: mature.follow(folder,int(time.time()*1000)) if module is mature else exit_audit.run(folder))
