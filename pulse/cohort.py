"""One immutable record per capture. Report matched effects only at the fixed endpoint."""
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from .capture import ROOT, MARKETS
from .data import digest
from .depth import replay

STORE = Path("cohort")
HOUR = 3600*10**9
LIMIT = 30


def classify(row):
    if not row["spans_start"] or row["observed"] < 5 or row["imbalance"] is None:
        return "insufficient"
    x = float(row["imbalance"])
    if x >= .70:
        return "strong"
    return "neutral" if abs(x) <= .20 else "other"


def contrast(groups):
    values = []
    for group in groups.values():
        if "strong" in group and "neutral" in group:
            values.append(mean(group["strong"])-mean(group["neutral"]))
    return dict(matched=len(values), difference_bp=mean(values) if values else None)


def aggregate(records):
    if len(records) != LIMIT:
        raise ValueError("Incomplete cohort")
    strata = defaultdict(lambda:defaultdict(list))
    rounds = defaultdict(lambda:defaultdict(list))
    failures = 0
    for record in records:
        local = defaultdict(list)
        for row in record["rows"]:
            if row["budget"] != 250:
                continue
            if row["status"] != "complete":
                failures += 1
                continue
            group = classify(row)
            value = float(row["net_bp"])
            band = row["entry_ns"]//(6*HOUR)%4
            local[row["market"],band,group].append(value)
            rounds[record["id"],row["round"]][group].append(value)
        for (market,band,group),values in local.items():
            strata[market,band][group].append(mean(values))
    return dict(incomplete_executions=failures, within_market=contrast(strata),
                simultaneous=contrast(rounds), rejected=sum("error" in r for r in records))


def append(folder):
    STORE.mkdir(exist_ok=True)
    records = [json.loads(p.read_text()) for p in sorted(STORE.glob("*.json"))]
    stamp = int(folder.name)
    if len(records) >= LIMIT or (records and stamp-records[-1]["id"] < 6*HOUR):
        raise ValueError("Capture limit or spacing violation")
    if stamp < 1797152423819397237:
        raise ValueError("Exclude earlier pilots")
    record = dict(id=stamp, hashes={p.name:digest(json.loads(p.read_text()))
                                  for p in folder.glob("*.json")})
    try:
        rows = list(replay(folder))
        if len(rows) != len(MARKETS)*8 or any(
                not stamp <= r["entry_ns"] <= stamp+300*10**9 or
                not 45 <= r["seconds"] <= 75 for r in rows):
            raise ValueError("Invalid capture timing")
        record["rows"] = rows
    except (OSError,ValueError,KeyError,ArithmeticError) as error:
        record.update(error=str(error),rows=[])
    with (STORE/f"{stamp}.json").open("x") as f:
        json.dump(record,f,default=str,sort_keys=True,indent=2)
    records.append(record)
    print(len(records),record.get("error","recorded"))
    if len(records) == LIMIT:
        print(aggregate(records))


if __name__ == "__main__":
    append(ROOT/str(int(sys.argv[1])))
