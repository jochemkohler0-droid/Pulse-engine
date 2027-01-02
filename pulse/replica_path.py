"""Secondary diagnostic on frozen selections."""
import sys
from . import depth_path as paths
from .depth_result import Path, read, digest, register

if __name__=="__main__":
    paths.ROOT=Path("data/depth-replica-dec29")
    source=Path("registry")/sys.argv[1]
    rows=read(source/"result.json")["rows"]
    keys=[k for g in read(next(Path("registry").glob("bbe1f56c*/result.json")))["bands"] for k in g["selected"]]
    plan=dict(source=source.name,rows=digest(rows),keys=keys,files={p:digest(Path(p).read_text()) for p in
         ("pulse/replica_path.py","pulse/depth_path.py","pulse/data.py","DEC30-PATH.md")})
    def audit():
        valid=[k for k in keys if rows[k]["status"]=="complete"]
        if len(valid)==len(keys):
            return paths.audit(rows,valid)
        result=paths.audit(rows,valid) if len(valid)>1 else dict(paths={})
        result["leave_one_out"]=None
        result["incomplete"]=[k for k in keys if k not in valid]
        return result
    print(digest(plan),flush=True)
    register("registry",plan,audit)
