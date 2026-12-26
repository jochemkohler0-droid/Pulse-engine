"""Offline replay of displayed depth. No synthetic price beyond the book."""
import csv
import json
import sys
from decimal import Decimal as D, ROUND_DOWN
from pathlib import Path

from .capture import PLAN, MARKETS
from .data import digest

FEE = D(PLAN["fee_bps"])/10000


def read(folder, name):
    row = json.loads((folder/f"{name}.json").read_text())
    if row.pop("sha") != digest(row):
        raise ValueError("Fingerprint mismatch")
    return row


def book(row, market):
    raw = row["data"]
    if raw["market"] != market or not 0 <= row["received"]-raw["timestamp"] <= 5_000_000_000:
        raise ValueError("Stale or mismatched book")
    bids, asks = [[(D(p),D(q)) for p,q in raw[side]] for side in ("bids","asks")]
    for levels in (bids[::-1],asks):
        if not levels or any(p <= 0 or q <= 0 for p,q in levels):
            raise ValueError("Empty or invalid level")
        if any(a[0] >= b[0] for a,b in zip(levels,levels[1:])):
            raise ValueError("Unsorted levels")
    if bids[0][0] >= asks[0][0]:
        raise ValueError("Crossed book")
    return bids, asks


def flow(row, minutes=1):
    end = row["received"]//1_000_000
    trades = {}
    for trade in row["data"]:
        if trades.setdefault(trade["id"],trade) != trade or trade["side"] not in ("buy","sell"):
            raise ValueError("Conflicting trade")
    totals = {"buy":D(0),"sell":D(0)}
    count = 0
    for trade in trades.values():
        if end-60000*minutes <= trade["timestamp"] < end:
            totals[trade["side"]] += D(trade["amount"])*D(trade["price"])
            count += 1
    total = sum(totals.values())
    return dict(observed=count,buy_eur=round(totals["buy"],2),sell_eur=round(totals["sell"],2),
                imbalance=round((totals["buy"]-totals["sell"])/total,4) if total else None,
                spans_start=any(t["timestamp"] < end-60000*minutes for t in trades.values()))


def walk(levels, limit, buy, decimals):
    qty = value = D(0)
    unit = D(1).scaleb(-decimals)
    for price, size in levels:
        remaining = (limit-value)/price if buy else limit-qty
        take = min(size,remaining).quantize(unit,rounding=ROUND_DOWN)
        if take <= 0:
            break
        qty += take
        value += price*take
    return qty, value


def estimate(asks, bids, budget, rule):
    if rule["feeCategory"] != "A" or rule["status"] != "trading" or rule["quote"] != "EUR":
        raise ValueError("Unsupported market")
    decimals = rule["quantityDecimals"]
    qty, cost = walk(asks,D(budget)/(1+FEE),True,decimals)
    sold, proceeds = walk(bids,qty,False,decimals)
    def valid(q,v):
        return q >= D(rule["minOrderInBaseAsset"]) and v >= D(rule["minOrderInQuoteAsset"])
    status = "complete"
    if not valid(qty,cost) or not valid(sold,proceeds):
        status = "minimum"
    elif cost*(1+FEE) < D(budget)*D(".999"):
        status = "entry_shortfall"
    elif sold != qty:
        status = "exit_shortfall"
    result = dict(budget=budget,status=status,units=qty,exit_units=sold)
    if status == "complete":
        result.update(entry_vwap=cost/qty,exit_vwap=proceeds/qty,
                      gross_bp=round((proceeds/cost-1)*10000,3),
                      net_bp=round((proceeds*(1-FEE)/cost/(1+FEE)-1)*10000,3))
    return result


def replay(folder):
    if json.loads((folder/"plan.json").read_text()) != json.loads(json.dumps(PLAN)):
        raise ValueError("Plan mismatch")
    rules = {x["market"]:x for x in read(folder,"markets")["data"]}
    for market in MARKETS:
        for i in range(PLAN["rounds"]-1):
            tape = read(folder,f"{i}-{market}-flow")
            first = read(folder,f"{i}-{market}")
            last = read(folder,f"{i+1}-{market}")
            if not (tape["path"] == market+"/trades?limit=500"
                    and tape["received"] <= first["data"]["timestamp"]
                    and first["received"] < last["data"]["timestamp"]):
                raise ValueError("Invalid timeline")
            bids,asks = book(first,market)
            later,_ = book(last,market)
            bid,ask = bids[0][0],asks[0][0]
            common = dict(market=market,round=i,entry_ns=first["data"]["timestamp"],
                          seconds=round((last["data"]["timestamp"]-first["data"]["timestamp"])/1e9,2),
                          spread_bp=round(20000*(ask-bid)/(ask+bid),3),**flow(tape))
            for budget in PLAN["budgets"]:
                immediate = estimate(asks,bids,budget,rules[market])
                delayed = estimate(asks,later,budget,rules[market])
                yield dict(**common, static_status=immediate["status"],
                           static_net_bp=immediate.get("net_bp"),
                           static_gross_bp=immediate.get("gross_bp"), **delayed)


if __name__ == "__main__":
    rows = list(replay(Path(sys.argv[1])))
    writer = csv.DictWriter(sys.stdout,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
