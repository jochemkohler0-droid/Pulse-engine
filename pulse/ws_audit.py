"""Transport counts only. Deltas have no synchronized initial state."""
import hashlib
import json
import sys
from pathlib import Path
from statistics import median
from .extension import ASSETS


def audit(path):
    payload = path.read_bytes()
    messages = [json.loads(line) for line in payload.splitlines()]
    report = dict(sha256=hashlib.sha256(payload).hexdigest(),size=len(payload),
                  first_receive_ns=messages[0]["received"],last_receive_ns=messages[-1]["received"],
                  markets={})
    for k in ASSETS:
        records = [r for r in messages if r["data"].get("market")==k]
        books = [r["data"]["nonce"] for r in records if r["data"]["event"]=="book"]
        trades = {r["data"]["id"] for r in records if r["data"]["event"]=="trade"}
        stamps = [r["data"].get("timestampNs",r["data"]["timestamp"]) for r in records]
        delays = [(r["received"]-t)/1e6 for r,t in zip(records,stamps)]
        report["markets"][k] = dict(unique_books=len(set(books)),trade_ids=len(trades),
            nonconsecutive=sum(y!=x+1 for x,y in zip(books,books[1:])),
            first_ns=min(stamps,default=None),last_ns=max(stamps,default=None),
            median_receipt_lag_ms=median(delays) if delays else None)
    return report


if __name__ == "__main__":
    print(json.dumps(audit(Path(sys.argv[1])),indent=2))
