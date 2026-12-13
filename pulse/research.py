"""Signal timestamps denote bar starts. Observability begins one minute later."""
from datetime import datetime, timezone
from statistics import mean, pstdev

from .data import M

LAGS = (1, 5, 15, 30, 60)
THRESHOLDS = (5, 10, 20, 30)


def change(bars, t, n):
    if all(t-i*M in bars for i in range(n+1)):
        return bars[t].close / bars[t-n*M].close - 1


def features(panel, market, t):
    bars = panel[market]
    if change(bars, t, 60) is None:
        return None
    w = [bars[t-i*M] for i in range(61)]
    returns = [a.close/b.close-1 for a, b in zip(w, w[1:])]
    volume = mean(b.volume for b in w[1:])
    sigma = pstdev(returns[5:])
    clock = datetime.fromtimestamp((t+M)/1000, timezone.utc)
    r = change(bars, t, 5)
    context = {k: change(v, t, 5) for k, v in panel.items()}
    result = dict(momentum=r, acceleration=r-change(bars, t-5*M, 5),
                  relative_volume=w[0].volume/volume if volume else None,
                  volume_delta=w[0].volume-w[1].volume,
                  turnover_proxy=w[0].close*w[0].volume,
                  volatility=pstdev(returns),
                  expansion=pstdev(returns[:5])/sigma if sigma else None,
                  breakout=w[0].close/max(b.high for b in w[1:])-1,
                  breadth_return=mean(x for x in context.values() if x is not None),
                  hour=clock.hour, weekend=clock.weekday() >= 5)
    for symbol in ("BTC-EUR", "ETH-EUR"):
        base = context.get(symbol)
        result[symbol] = None if base is None else r-base
    return result


def signals(f):
    if not f:
        return set()
    tests = dict(momentum=f["momentum"] > .01, breakout=f["breakout"] > 0,
                 volume=(f["relative_volume"] or 0) >= 3,
                 squeeze=f["expansion"] is not None and f["expansion"] < .5,
                 reversal=f["momentum"] < -.03,
                 anticipation=-.005 <= f["breakout"] <= 0 and f["momentum"] > 0)
    return {name for name, passed in tests.items() if passed}


def labels(bars, t):
    """Emit every eligible anchor including negatives. Never feed into signals."""
    anchor = bars[t].close
    for horizon in LAGS:
        future = [bars.get(t+i*M) for i in range(1, horizon+1)]
        if None in future:
            break
        for pct in THRESHOLDS:
            up = next((b.t for b in future if b.high*100 >= anchor*(100+pct)), None)
            down = next((b.t for b in future if b.low*100 <= anchor*(100-pct)), None)
            yield horizon, pct, up, down


def study(panel, name, t):
    for horizon, pct, up, down in labels(panel[name], t):
        for lag in LAGS:
            f = features(panel, name, t-lag*M)
            if f:
                yield dict(anchor=t, horizon=horizon, threshold=pct, lag=lag,
                           hit=up, shock=down, features=f,
                           failed="breakout" in signals(f) and up is None)


def event_rates(rows, required):
    """Descriptive rates for ONE market/horizon/threshold/lag, spaced by horizon."""
    eligible = hits = predicted = correct = shocks = 0
    boundary = -1
    key = None
    for row in sorted(rows, key=lambda x: x["anchor"]):
        current = row["horizon"], row["threshold"], row["lag"]
        if key and key != current:
            raise ValueError("Stratify before aggregation")
        key = current
        if row["anchor"] < boundary:
            continue
        boundary = row["anchor"] + row["horizon"]*M
        observed = row["hit"] is not None
        signal = set(required) <= signals(row["features"])
        eligible += 1
        hits += observed
        predicted += signal
        correct += signal and observed
        shocks += row["shock"] is not None
    return dict(n=eligible, shocks=shocks, signals=predicted,
                false_positives=predicted-correct,
                unconditional=hits/eligible if eligible else None,
                conditional=correct/predicted if predicted else None)
