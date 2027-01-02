"""Audit dated EUR rule snapshots without reading prices."""
from pathlib import Path
from .four_slot import read, register, digest

FIELDS = "status feeCategory tickSize quantityDecimals minOrderInBaseAsset minOrderInQuoteAsset".split()
IDS = "f94ee5f0 4a4fcf37 bbe1f56c fa24963d 131d7615 03ae6271 5f1b73ef 3a956c5a".split()


def audit(plan):
    panel = set(read(next(Path("registry").glob("fcdd4717*/plan.json")))["survivors"])
    previous, last, rows = {}, 0, []
    for path, key in plan["inputs"]:
        page = read(Path(path))
        expected = read(next(Path("registry").glob(key+"*/result.json")))["hashes"]["markets"]
        if page.pop("sha") != expected or digest(page) != expected or page["received"] <= last:
            raise ValueError("Invalid metadata provenance")
        last = page["received"]
        eur = [r for r in page["data"] if r["quote"] == "EUR"]
        current = {r["market"]: r for r in eur}
        if not current or len(current) != len(eur):
            raise ValueError("Invalid market set")
        changed = {f: sorted(k for k in previous.keys() & current.keys()
                             if previous[k][f] != current[k][f]) for f in FIELDS}
        rows.append(dict(received=last, count=len(current), missing=sorted(panel-current.keys()),
                         added=sorted(current.keys()-previous.keys()) if previous else [],
                         removed=sorted(previous.keys()-current.keys()), changes=changed,
                         affected=sorted(panel.intersection(set().union(*changed.values())))))
        previous = current
    return rows


if __name__ == "__main__":
    paths = [f"data/{root}/{stage}/markets.json"
             for root in ("depth-dec29", "depth-replica-dec29", "four-slot-1", "four-slot-2")
             for stage in ("entry", "exit")]
    plan = dict(study="H-MOM-0 adjacent EUR rule changes and frozen panel gaps",
                inputs=list(zip(paths, IDS)), fields=FIELDS, code=digest(Path(__file__).read_text()))
    print(digest(plan))
    for r in register("registry", plan, lambda: audit(plan)):
        print(r["count"], r["missing"], r["added"], r["removed"],
              {k: len(v) for k,v in r["changes"].items() if v}, r["affected"])
