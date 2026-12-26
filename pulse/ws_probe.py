"""Optional public transport diagnostic using websockets 16. No persistent service."""
import json
import time
from pathlib import Path
from .extension import ASSETS


def probe():
    from websockets.sync.client import connect
    folder = Path("data/ws")
    folder.mkdir(parents=True,exist_ok=True)
    path = folder/f"{time.time_ns()}.jsonl"
    print(path,flush=True)
    with connect("wss://ws.bitvavo.com/v2/",open_timeout=6,close_timeout=2) as ws, path.open("x") as out:
        ws.send(json.dumps(dict(action="subscribe",channels=[
            dict(name=k,markets=ASSETS) for k in ("trades","book")])))
        deadline = time.monotonic()+90
        while time.monotonic() < deadline and out.tell() < 3_000_000:
            try:
                message = ws.recv(timeout=max(.001,deadline-time.monotonic()))
            except TimeoutError:
                break
            payload = json.loads(message)
            out.write(json.dumps(dict(received=time.time_ns(),data=payload))+"\n")
            if payload.get("event") == "error":
                print(payload)
                break


if __name__ == "__main__":
    probe()
