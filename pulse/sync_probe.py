"""Bounded, public, snapshot-anchored observation."""
import json
import time
from pathlib import Path
from .data import get
from .extension import ASSETS


def capture():
    from websockets.sync.client import connect
    folder = Path("data/ws")
    folder.mkdir(parents=True,exist_ok=True)
    path = folder/f"{time.time_ns()}.jsonl"
    print(path,flush=True)
    with connect("wss://ws.bitvavo.com/v2/",open_timeout=6,close_timeout=2,
                 max_queue=1024) as ws, path.open("x") as out:
        def save(payload):
            out.write(json.dumps(dict(received=time.time_ns(),data=payload))+"\n")
        ws.send(json.dumps(dict(action="subscribe",channels=[
            dict(name=k,markets=ASSETS) for k in ("trades","book")])))
        reply = json.loads(ws.recv(timeout=6))
        save(reply)
        if reply.get("event")!="subscribed":
            raise ValueError("Subscription failed")
        deadline = time.monotonic()+145
        for k in ASSETS:
            save(dict(event="snapshot",**get(k+"/book?depth=100")))
        while time.monotonic()<deadline and out.tell()<6_000_000:
            try:
                payload = json.loads(ws.recv(timeout=max(.001,deadline-time.monotonic())))
            except TimeoutError:
                break
            save(payload)
            if payload.get("event")=="error":
                break


if __name__ == "__main__":
    capture()
