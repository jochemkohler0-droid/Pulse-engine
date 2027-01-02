"""Observed OHLCV windows. A missing minute never supplies a price."""
from math import sqrt
from .data import M


def window(bars, t, confirmed=(), minimum=12):
    times = range(t-60*M, t+M, M)
    mask = tuple(1 if i in bars else 0 if i in confirmed else -1 for i in times)
    rows = [bars[i] for i in times if i in bars]
    if not 2 <= minimum <= 61 or any(i in confirmed and i in bars for i in times):
        raise ValueError("Invalid coverage or conflicting evidence")
    result = dict(mask=mask, frequency=len(rows)/61,
                  age_minutes=(t-rows[-1].t)//M if rows else None,
                  strict=None, clock=None, observation=None)
    if t not in bars or len(rows) < minimum:
        return result

    def summarize(history, reference):
        last = history[-1]
        changes = [b.close/a.close-1 for a,b in zip(history, history[1:])]
        turnover = sum(b.volume*b.close for b in history)
        return dict(momentum=last.close/reference.close-1,
                    distance=last.close/max(b.high for b in history[:-1])-1,
                    volatility=sqrt(sum(x*x for x in changes)/len(changes)),
                    span=(t-history[0].t)//M, reference_age=(t-reference.t)//M,
                    turnover=turnover, liquid=turnover >= 1000,
                    previous_gap=(t-history[-2].t)//M)

    recent = [b for b in rows[:-1] if b.t >= t-5*M]
    if recent:
        result["clock"] = summarize(rows, recent[0])
        if len(rows) == 61:
            result["strict"] = result["clock"]
    result["observation"] = summarize(rows[-minimum:], rows[-min(6,minimum)])
    return result


def outcome(bars, t, confirmed=()):
    """True = witnessed, False = fully covered negative, None = censored."""
    unknown = False
    for i in range(t+M,t+61*M,M):
        if i in bars:
            if bars[i].high*100 >= bars[t].close*105:
                return True
        elif i not in confirmed:
            unknown = True
    return None if unknown else False


def clusters(times, span=60*M):
    """Connected components of overlapping forward windows across all symbols."""
    count = 0
    boundary = None
    for t in sorted(times):
        if boundary is None or t >= boundary:
            count += 1
        boundary = t+span
    return count


def trade_activity(timestamps, decision, complete_since):
    """Use only a verified gap-free trade tape, millisecond inputs."""
    if complete_since is None or complete_since > decision-60*M:
        return None
    observed = [t for t in timestamps if complete_since <= t < decision]
    return dict(last_trade_age_ms=decision-max(observed) if observed else None,
                trades_per_minute=sum(t >= decision-60*M for t in observed)/60)
