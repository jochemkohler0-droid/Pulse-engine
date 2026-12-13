"""Fixed development dates only. No user-supplied time ranges."""
import sys
import time
from pathlib import Path
from .data import M, collect, get

DAY = 1440*M
START = 1788220800000
CORE = ("BTC", "ETH", "ICNT")
SYMBOLS = CORE + ("XRP", "SOL", "ADA", "LINK", "DOT", "AAVE", "GRT")
ROOT = Path("data/phase2")


def acquire(full=False):
    deadline = time.monotonic() + 600
    for day in range(8 if full else 1):
        for symbol in SYMBOLS if full else CORE:
            if time.monotonic() > deadline:
                raise TimeoutError("Sample budget exhausted")
            start = START + day*DAY
            bars, gaps, key = collect(ROOT, symbol+"-EUR", start, start+DAY, get)
            print(day, symbol, len(bars), len(gaps), key, flush=True)


if __name__ == "__main__":
    acquire(sys.argv[1:] == ["week"])
