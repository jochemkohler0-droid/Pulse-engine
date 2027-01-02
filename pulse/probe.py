"""Small retention probe only. Never computes returns."""
import time
from .data import M, collect, get


def main():
    active = {r["market"]: r for r in get("markets")
              if r["quote"] == "EUR" and r["status"] == "trading"}
    print("Active EUR", len(active), flush=True)
    end = int(time.time() // 3600 - 1) * 60 * M
    for name in ("BTC-EUR", "ETH-EUR", "ICNT-EUR"):
        if name in active:
            for days in (90, 1):
                stop = end - days * 1440 * M
                bars, missing, key = collect("data", name, stop - 60*M, stop)
                print(name, days, stop, len(bars), len(missing), key, flush=True)
                if name == "BTC-EUR" and not bars:
                    raise RuntimeError("BTC coverage unavailable")


if __name__ == "__main__":
    main()
