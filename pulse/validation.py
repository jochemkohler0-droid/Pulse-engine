"""Operate only on development and validation data. No test reader."""
import json
import random
from pathlib import Path
from statistics import mean

from .data import M, digest


def folds(start, validation, locked, width, purge=None, embargo=None,
          lookback=60*M, horizon=60*M, holding=30*M, latency=2*M):
    required = max(lookback, horizon, holding+2*latency)
    purge = required if purge is None else purge
    embargo = required if embargo is None else embargo
    if min(purge, embargo) < required:
        raise ValueError("Buffer shorter than dependence window")
    if not (start < validation-purge < validation < locked and width > purge and embargo >= 0):
        raise ValueError("Invalid boundaries")
    while validation + width <= locked:
        yield (start, validation-purge), (validation, validation+width-purge)
        validation += width + embargo


def block_interval(returns, block, seed=7, draws=1000):
    """Use synchronized portfolio returns, never independent trade samples."""
    n = len(returns)
    if not 1 <= block <= n//2 or draws < 100:
        raise ValueError("Insufficient blocks or draws")
    rng = random.Random(seed)
    estimates = []
    for _ in range(draws):
        sample = []
        while len(sample) < n:
            start = rng.randrange(n-block+1)
            sample.extend(returns[start:start+block])
        estimates.append(mean(sample[:n]))
    estimates.sort()
    return estimates[int(.025*draws)], estimates[int(.975*draws)]


def holm(pvalues):
    adjusted = [0.] * len(pvalues)
    previous = 0.
    for rank, i in enumerate(sorted(range(len(pvalues)), key=pvalues.__getitem__)):
        if not 0 <= pvalues[i] <= 1:
            raise ValueError("Invalid probability")
        previous = max(previous, min(1., (len(pvalues)-rank)*pvalues[i]))
        adjusted[i] = previous
    return adjusted


def register(root, specification, run):
    """Reserve each experiment before running, preserving exceptions and failures."""
    key = digest(specification)
    folder = Path(root) / key
    folder.mkdir(parents=True, exist_ok=False)
    (folder/"plan.json").write_text(json.dumps(specification, sort_keys=True))
    try:
        result = run()
        payload = json.dumps(result, allow_nan=False)
    except Exception as error:
        (folder/"failed.json").write_text(json.dumps({"error": str(error)}))
        raise
    (folder/"result.json").write_text(payload)
    return result


def diagnostics(result):
    """Group partial fills by position. Open portfolios have no final return."""
    balances, outcomes = {}, []
    for _, name, qty, cash in result["trades"]:
        units, pnl = balances.get(name, (0, 0))
        units = round(units + qty, 14)
        if abs(units) < 1e-12:
            outcomes.append(pnl+cash)
            balances.pop(name, None)
        else:
            balances[name] = units, pnl+cash
    gains = sum(max(p,0) for p in outcomes)
    losses = -sum(min(p,0) for p in outcomes)
    return dict(closed=len(outcomes), drawdown=result["drawdown"],
                profit_factor=gains/losses if losses else None,
                profit_without_top_five=sum(sorted(outcomes, reverse=True)[5:]),
                net_return=None if result["positions"] else result["cash"]/1000-1)
