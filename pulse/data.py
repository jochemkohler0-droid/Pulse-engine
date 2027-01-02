"""Public, bounded minute archives. All boundaries are UTC milliseconds."""
import hashlib
import json
import math
import re
import time
from pathlib import Path
from typing import NamedTuple
from urllib.error import HTTPError
from urllib.request import urlopen

M = 60000


class Bar(NamedTuple):
    t: int
    open: float
    high: float
    low: float
    close: float
    volume: float


def get(path):
    for attempt in range(3):
        time.sleep(1)
        try:
            with urlopen("https://api.bitvavo.com/v2/" + path, timeout=8) as response:
                return json.load(response)
        except OSError as error:
            delay = 2 ** attempt
            if isinstance(error, HTTPError):
                if error.code == 429:
                    delay = max(delay, float(error.headers.get("Retry-After", 60)))
                elif error.code < 500:
                    raise
            if attempt == 2 or delay > 10:
                raise
            time.sleep(delay)


def normalize(rows, start, end, now, confirmed_empty=()):
    if not isinstance(rows, list) or start % M or end % M or start >= end:
        raise ValueError("Invalid response or range")
    bars = {}
    for timestamp, *values in rows:
        if type(timestamp) is not int or timestamp % M:
            raise ValueError("Invalid time")
        if not start <= timestamp < end or timestamp + M > now:
            continue
        b = Bar(timestamp, *map(float, values))
        if not (all(map(math.isfinite, b)) and 0 < b.low <= b.open <= b.high
                and b.low <= b.close <= b.high and b.volume >= 0):
            raise ValueError("Invalid OHLCV")
        if bars.setdefault(timestamp, b) != b:
            raise ValueError("Conflicting duplicate")
    expected = set(range(start, min(end, now // M * M), M))
    empty = set(confirmed_empty)
    if not empty <= expected - bars.keys():
        raise ValueError("Contradictory trade evidence")
    return dict(sorted(bars.items())), sorted(expected - bars.keys() - empty)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     allow_nan=False).encode()).hexdigest()


def collect(root, market, start, end, fetch=get):
    now = int(time.time() * 1000)
    if not re.fullmatch("[A-Z0-9]+-EUR", market) or end > now or not (
            start % M == end % M == 0 and 0 < end - start <= 1440 * M):
        raise ValueError("Only completed EUR windows up to one day")
    folder = Path(root) / "raw" / market
    folder.mkdir(parents=True, exist_ok=True)
    records = []
    for left in range(start, end, 720 * M):
        right = min(left + 720 * M, end)
        path = f"{market}/candles?interval=1m&start={left}&end={right}&limit=1440"
        file = folder / f"{left}-{right}.json"
        if file.exists():
            page = json.loads(file.read_text())
            if page["path"] != path or digest(page["rows"]) != page["sha256"]:
                raise ValueError("Corrupt checkpoint")
            rows = page["rows"]
        else:
            rows = fetch(path)
            valid, _ = normalize(rows, left, right, now)
            if rows and not valid:
                raise ValueError("Response outside requested window")
            page = dict(path=path, rows=rows, sha256=digest(rows), fetched_ms=int(time.time()*1000))
            temp = file.with_suffix(".tmp")
            temp.write_text(json.dumps(page))
            temp.replace(file)
        records.extend(rows)
    bars, unknown = normalize(records, start, end, now)
    return bars, unknown, digest([market, start, end, list(bars.values())])
