"""Fixed panel summaries. All return units are basis points."""
import json
import random
import sys
from pathlib import Path
from statistics import mean
from .data import digest
from .depth import read, book, flow, estimate
from .extension import ASSETS, HORIZONS
from .validation import register


def depth(levels):
    return float(sum(p*q for p,q in levels[:10]))


def features(folder, k, minutes=1):
    before = read(folder,k+"-before")
    tape = read(folder,k+"-tape")
    signal = read(folder,k+"-signal")
    if not before["received"] <= tape["received"] <= signal["data"]["timestamp"]:
        raise ValueError("Invalid signal timing")
    bid,ask = book(signal,k)
    old = book(before,k)[1]
    b,a = depth(bid),depth(ask)
    spread = float(20000*(ask[0][0]-bid[0][0])/(ask[0][0]+bid[0][0]))
    summary = flow(tape,minutes)
    end = tape["received"]//10**6
    trades = sorted({x["id"]:x for x in tape["data"]
                     if end-60000*minutes <= x["timestamp"] < end}.values(),
                    key=lambda x:(x["timestamp"],x["id"]))
    signed = [0.,0.]
    buying = 0.
    for x in trades:
        value = float(x["amount"])*float(x["price"])
        signed[int(x["timestamp"] >= end-30000*minutes)] += value if x["side"]=="buy" else -value
        if x["side"]=="buy" and x["timestamp"]*10**6 >= before["data"]["timestamp"]:
            buying += value
    prices = [float(x["price"]) for x in trades]
    rms = (mean(((y/x-1)*10000)**2 for x,y in zip(prices,prices[1:]))**.5
           if len(prices)>1 else None)
    turnover = float(summary["buy_eur"]+summary["sell_eur"])
    eligible = summary["spans_start"] and len(trades)>=5 and summary["imbalance"] is not None
    flags = {}
    if eligible:
        flags = dict(book=(b-a)/(b+a)>=.2,flow=float(summary["imbalance"])>=.7,
                     turnover=turnover>=10000,acceleration=signed[1]>signed[0],
                     persistent=min(signed)>0,depth=b+a>=25000,
                     refill_proxy=buying>0 and a>=depth(old),
                     spread=spread<=5,volatility=rms>=5,
                     divergence=sum(signed)>0 and prices[-1]<=prices[0])
        flags["joint"] = flags["flow"] and flags["book"]
        flags["flow_acceleration_price"] = (flags["flow"] and flags["acceleration"]
                                            and prices[-1] > prices[0])
    return dict(**summary,flags=flags,spread=spread,bid_eur=b,ask_eur=a,
                ask_change=a-depth(old),signed_halves=signed,rms=rms,
                book_imbalance=(b-a)/(b+a),signal_received=signal["received"])


def path(folder,k,rule,f):
    entry = read(folder,k+"-0")
    opened = entry["data"]["timestamp"]
    latency = (opened-f["signal_received"])/1e9
    if latency<=0:
        raise ValueError("Entry precedes observation")
    bids,asks = book(entry,k)
    marks = []
    rows = {}
    for h in (0,*HORIZONS):
        exit_row = read(folder,f"{k}-{h}")
        delay = (exit_row["data"]["timestamp"]-opened)/1e9
        later = book(exit_row,k)[0]
        fill = estimate(asks,later,250,rule)
        if abs(delay-h)>5 or fill["status"]!="complete":
            rows[h] = dict(seconds=delay,status="timing" if abs(delay-h)>5 else fill["status"])
            continue
        net = float(fill["net_bp"])
        marks.append(net)
        rows[h] = dict(seconds=delay,status="complete",gross=float(fill["gross_bp"]),
                       net=net,stress=net-20,mfe=max([0]+marks),mae=min([0]+marks),
                       buy_walk=float((fill["entry_vwap"]/asks[0][0]-1)*10000),
                       sell_walk=float((1-fill["exit_vwap"]/later[0][0])*10000))
    return dict(entry_ns=opened,latency=latency,rows=rows)


def stats(rows):
    if not rows:
        return dict(n=0)
    return dict(n=len(rows),wins=sum(r["net"]>0 for r in rows),
                win_rate=mean(r["net"]>0 for r in rows),
                **{key:round(mean(r[key] for r in rows),4)
                   for key in ("gross","net","stress","mfe","mae")})


def study(folder,minutes=1):
    rules = {r["market"]:r for r in read(folder,"markets")["data"]}
    data = {}
    for k in ASSETS:
        f = features(folder,k,minutes)
        data[k] = dict(features=f,**path(folder,k,rules[k],f))
    summary = {}
    for h in HORIZONS:
        group = {k:r["rows"][h] for k,r in data.items()
                 if r["rows"][h]["status"]=="complete"}
        pool = [k for k in group if data[k]["features"]["flags"]]
        summary[h] = dict(all=stats(list(group.values())),eligible=stats([group[k] for k in pool]))
        for flag in sorted({s for k in pool for s in data[k]["features"]["flags"]}):
            selected = [group[k] for k in pool if data[k]["features"]["flags"][flag]]
            control = random.Random(7).sample(pool,len(selected))
            summary[h][flag] = dict(test=stats(selected),random=stats([group[k] for k in control]))
    return dict(data=data,summary=summary)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    plan = dict(capture=root.name,protocol=digest(Path("EXTENSION.md").read_text()),
                source={p.name:digest(p.read_text()) for p in Path("pulse").glob("*.py")},
                hashes={p.name:digest(json.loads(p.read_text())) for p in root.glob("*.json")})
    print(digest(plan))
    result = register("registry",plan,lambda:json.loads(json.dumps({m:study(root,m) for m in (1,5)},default=str)))
    for h,s in result["5"]["summary"].items():
        print(h,s["all"],s["eligible"])
