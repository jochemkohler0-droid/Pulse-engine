"""One bounded public REST sample. No order endpoints."""
import json
import time
from pathlib import Path
from .data import get, digest

ROOT = Path("data/phase3")
MARKETS = ("BTC-EUR", "LINK-EUR", "ICNT-EUR")
PLAN = dict(markets=MARKETS, rounds=3, spacing_seconds=60, depth=100,
            tape_limit=500, budgets=[50,250,500,1000], fee_bps=25)


def capture():
    folder = ROOT / str(time.time_ns())
    folder.mkdir(parents=True)
    print(folder, flush=True)
    (folder/"plan.json").write_text(json.dumps(PLAN))

    def record(name, path):
        start = time.time_ns()
        data = get(path)
        received = time.time_ns()
        row = dict(path=path,start=start,received=received,data=data)
        (folder/f"{name}.json").write_text(json.dumps(dict(**row,sha=digest(row))))
        print(name, received, flush=True)

    record("markets","markets")
    origin = time.monotonic()
    for i in range(PLAN["rounds"]):
        time.sleep(max(0,origin+i*PLAN["spacing_seconds"]-time.monotonic()))
        for market in MARKETS:
            if i < PLAN["rounds"]-1:
                record(f"{i}-{market}-flow",f"{market}/trades?limit=500")
            record(f"{i}-{market}",f"{market}/book?depth=100")


if __name__ == "__main__":
    capture()
