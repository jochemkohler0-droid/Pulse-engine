"""One bounded development panel, independent of the sealed cohort."""
import json
import time
from pathlib import Path
from .data import get,digest

ASSETS = ("ETH-EUR","SOL-EUR","XRP-EUR")
HORIZONS = (10,30,60,300)


def collect():
    folder = Path("data/extension") / str(time.time_ns())
    folder.mkdir(parents=True)
    print(folder,flush=True)

    def save(name,path):
        start = time.time_ns()
        data = get(path)
        row = dict(start=start,received=time.time_ns(),path=path,data=data)
        (folder/(name+".json")).write_text(json.dumps(dict(**row,sha=digest(row))))

    save("markets","markets")
    for k in ASSETS:
        save(k+"-before",k+"/book?depth=100")
    time.sleep(25)
    for k in ASSETS:
        save(k+"-tape",k+"/trades?limit=500")
        save(k+"-signal",k+"/book?depth=100")
    start = time.monotonic()
    for horizon in (0,*HORIZONS):
        time.sleep(max(0,start+horizon-time.monotonic()))
        for k in ASSETS:
            save(f"{k}-{horizon}",k+"/book?depth=100")
        print(horizon,flush=True)


if __name__ == "__main__":
    collect()
