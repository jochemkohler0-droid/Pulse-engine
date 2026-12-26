"""Long-only shared cash ledger. Cost assumptions in basis points per side."""
from dataclasses import dataclass
from math import ceil, floor

from .data import M


@dataclass(frozen=True)
class Rules:
    tick: float
    decimals: int
    minimum: float
    base_min: float

    @classmethod
    def from_market(cls, row):
        if row["feeCategory"] != "A" or row["quote"] != "EUR" or row["status"] != "trading":
            raise ValueError("Unsupported fee or market")
        return cls(float(row["tickSize"]), int(row["quantityDecimals"]),
                   float(row["minOrderInQuoteAsset"]), float(row["minOrderInBaseAsset"]))


@dataclass(frozen=True)
class Costs:
    fee: float = 25
    half_spread: float = 5
    slippage: float = 5
    impact: float = 5
    participation: float = .01
    latency: int = 2
    adverse: bool = False


SCENARIOS = {
    "optimistic": Costs(half_spread=0, slippage=0, impact=0),
    "base": Costs(),
    "conservative": Costs(half_spread=15, slippage=10, impact=15),
    "stress": Costs(half_spread=0, slippage=0, impact=0, adverse=True),
}


def fill(bar, rule, budget, units, costs):
    """Buy for budget or sell units. Capacity is a scenario, never observed depth."""
    buy = units is None
    limit = bar.volume * costs.participation
    if limit <= 0:
        return None
    side = 1 if buy else -1
    reference = (bar.high if buy else bar.low) if costs.adverse else bar.open
    friction = costs.half_spread + costs.slippage + costs.impact
    price = (ceil if buy else floor)(reference*(1+side*friction/10000)/rule.tick)*rule.tick
    net = price*(1+side*costs.fee/10000)
    if net <= 0:
        return None
    scale = 10**rule.decimals
    capacity = floor(limit*scale)
    requested = floor(budget/net*scale) if buy else round(units*scale)
    quantity = min(capacity, requested)/scale
    if quantity < rule.base_min or quantity*price < rule.minimum or not quantity:
        return None
    return quantity, -side*quantity*net


def simulate(panel, rules, orders, slots=1, costs=Costs(), holding=15,
             stop=.03, target=.05, trail=None, dynamic=False, groups=None,
             end=None, deterioration=False, start=None):
    """Orders map bar start to ranked (market, past volatility) pairs."""
    if slots not in (1, 2, 4) or costs.latency < 2 or not 0 < costs.participation <= 1:
        raise ValueError("Invalid portfolio or execution settings")
    cash = peak = 1000.
    positions, pending, marks = {}, {}, {}
    trades, missed, equity = [], [], []
    drawdown = 0.
    groups = groups or {}
    times = sorted({t for series in panel.values() for t in series})
    dust = []
    stale = retries = 0
    if end is not None:
        times = range(start if start is not None else min(times), end, M)
    for t in times:
        closing = end is not None and t >= end-10*M
        available = cash
        occupied = set(positions)
        for name, series in panel.items():
            if t in series:
                marks[name] = series[t].close
        for name, (qty, entry, opened, high) in list(positions.items()):
            bar = panel[name].get(t)
            due = closing or pending.get(name, t+1) <= t or t-opened >= (holding+costs.latency)*M
            if not bar:
                stale += 1
                retries += int(due)
                continue
            if due:
                result = fill(bar, rules[name], 0, qty, costs)
                if result:
                    sold, delta = result
                    cash += delta
                    trades.append((t, name, -sold, delta))
                    qty = round(qty-sold, rules[name].decimals)
                    if qty == 0:
                        del positions[name]
                        pending.pop(name, None)
                        continue
                else:
                    missed.append((t, name, "exit"))
                # Permanently impair unsellable remnants. Never return their value to cash.
                if qty < rules[name].base_min or qty*bar.close < rules[name].minimum:
                    dust.append((t,name,qty,qty*bar.close))
                    del positions[name]
                    pending.pop(name, None)
                    continue
            high = max(high, bar.close)
            positions[name] = qty, entry, opened, high
            previous = panel[name].get(t-5*M)
            if ((deterioration and previous and bar.close < previous.close)
                    or bar.low <= entry*(1-stop)
                    or bar.close >= entry*(1+target)
                    or (trail and bar.close <= high*(1-trail))):
                pending.setdefault(name, t+costs.latency*M)
        for name, vol in orders.get(t-costs.latency*M, []):
            bar = panel[name].get(t)
            conflict = any(groups.get(k,k) == groups.get(name,name) for k in occupied)
            if closing or not bar or conflict or len(occupied) >= slots:
                missed.append((t, name, "unavailable"))
                continue
            budget = available/(slots-len(occupied))
            if dynamic:
                budget *= min(1, .01/max(.001, vol))
            result = fill(bar, rules[name], budget, None, costs)
            if not result:
                missed.append((t, name, "size"))
                continue
            qty, delta = result
            cash += delta
            trades.append((t, name, qty, delta))
            available += delta
            occupied.add(name)
            positions[name] = qty, -delta/qty, t, bar.close
        value = cash + sum(p[0]*marks[k] for k,p in positions.items())
        peak = max(peak, value)
        drawdown = max(drawdown, 1-value/peak)
        equity.append((t,value))
    seen = set(times)
    for t, batch in orders.items():
        if t+costs.latency*M not in seen:
            missed.extend((t+costs.latency*M,k,"missing") for k,_ in batch)
    return dict(dust=dust, stale_minutes=stale, exit_gaps=retries,
                marked=equity[-1][1] if equity else cash,
                cash_floor=cash/1000-1, resolved=not positions,
                cash=cash, positions=positions, equity=equity, trades=trades,
                missed=missed, drawdown=drawdown)
