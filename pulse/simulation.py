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
    half_spread: float = 20
    slippage: float = 15
    impact: float = 30
    participation: float = .01
    latency: int = 2


def fill(bar, rule, budget, units, costs):
    """Buy for budget or sell units. Capacity is a scenario, never observed depth."""
    buy = units is None
    limit = bar.volume * costs.participation
    if limit <= 0:
        return None
    side = 1 if buy else -1
    worst = bar.high if buy else bar.low
    friction = costs.half_spread + costs.slippage + costs.impact
    price = (ceil if buy else floor)(worst*(1+side*friction/10000)/rule.tick)*rule.tick
    net = price*(1+side*costs.fee/10000)
    if net <= 0:
        return None
    scale = 10**rule.decimals
    quantity = floor(min(limit, budget/net if buy else units)*scale)/scale
    if quantity < rule.base_min or quantity*price < rule.minimum or not quantity:
        return None
    return quantity, -side*quantity*net


def simulate(panel, rules, orders, slots=1, costs=Costs(), holding=15,
             stop=.03, target=.05, trail=None, dynamic=False, groups=None):
    """Orders map bar start to ranked (market, past volatility) pairs."""
    if slots not in (1, 2, 4) or costs.latency < 2 or not 0 < costs.participation <= 1:
        raise ValueError("Invalid portfolio or execution settings")
    cash = peak = 1000.
    positions, pending, marks = {}, {}, {}
    trades, missed, equity = [], [], []
    drawdown = 0.
    groups = groups or {}
    times = sorted({t for series in panel.values() for t in series})
    for t in times:
        available = cash
        occupied = set(positions)
        for name, series in panel.items():
            if t in series:
                marks[name] = series[t].close
        for name, (qty, entry, opened, high) in list(positions.items()):
            bar = panel[name].get(t)
            if not bar:
                continue
            if pending.get(name, t+1) <= t:
                result = fill(bar, rules[name], 0, qty, costs)
                if result:
                    sold, delta = result
                    cash += delta
                    trades.append((t, name, -sold, delta))
                    qty = round(qty-sold, rules[name].decimals)
                    if qty == 0:
                        del positions[name], pending[name]
                        continue
                else:
                    missed.append((t, name, "exit"))
            high = max(high, bar.close)
            positions[name] = qty, entry, opened, high
            if (t-opened >= holding*M or bar.low <= entry*(1-stop)
                    or bar.close >= entry*(1+target)
                    or (trail and bar.close <= high*(1-trail))):
                pending.setdefault(name, t+costs.latency*M)
        for name, vol in orders.get(t-costs.latency*M, []):
            bar = panel[name].get(t)
            conflict = any(groups.get(k,k) == groups.get(name,name) for k in occupied)
            if not bar or conflict or len(occupied) >= slots:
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
    return dict(cash=cash, positions=positions, equity=equity, trades=trades,
                missed=missed, drawdown=drawdown)
