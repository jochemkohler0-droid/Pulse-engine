"""Offline diagnostic. All decisions use local receipt time."""
import hashlib
import json
import sys
from decimal import Decimal as D
from pathlib import Path
from .data import digest
from .depth import estimate, read, book
from .extension import ASSETS
from .validation import register

S = 10**9


def apply(side,changes):
    for price,size in changes:
        p,q = D(price),D(size)
        if p<=0 or q<0:
            raise ValueError("Invalid update")
        if q:
            side[p]=q
        else:
            side.pop(p,None)


def replay(messages,k,rule,*,delay_ms=250):
    if delay_ms not in (250,1000):
        raise ValueError("Unregistered delay")
    ack = messages[0]
    if any(k not in ack["data"]["subscriptions"][c] for c in ("book","trades")):
        raise ValueError("Subscription incomplete")
    decision = ack["received"]+75*S
    entry = decision+delay_ms*1_000_000
    if messages[-1]["received"]<entry+60*S:
        raise ValueError("Stream truncated")
    buys = {}
    seen = set()
    added = removed = linked = bought = sold = D(0)
    marks = []
    applied = 0
    initial = None
    previous = ack["received"]
    for row in messages[1:]:
        t,x = row["received"],row["data"]
        if t<previous or x["event"]=="error":
            raise ValueError("Clock reversal or stream error")
        previous=t
        if t>entry+60*S:
            break
        if x.get("market")!=k:
            continue
        active = decision-60*S <= t < decision
        if x["event"]=="snapshot":
            if t>=decision-60*S:
                raise ValueError("Late snapshot")
            bid,ask = map(dict,book(row,k))
            floor,ceiling = min(bid),max(ask)
            initial=nonce=x["nonce"]
            continue
        if x["event"]=="trade":
            if active and x["id"] not in seen:
                seen.add(x["id"])
                p = D(x["price"])
                value = p*D(x["amount"])
                if x["side"]=="buy":
                    bought += value
                    buys[p]=t
                elif x["side"]=="sell":
                    sold += value
                else:
                    raise ValueError("Unknown side")
            continue
        if x["event"]!="book":
            continue
        if initial is None:
            raise ValueError("No snapshot")
        if x["nonce"]<=initial and not applied:
            continue
        if x["nonce"]!=nonce+1:
            raise ValueError("Nonconsecutive book")
        nonce=x["nonce"]
        applied+=1
        if active:
            bound=min(ask)*D("1.001")
            for price,size in x["asks"]:
                p=D(price)
                if p<=min(bound,ceiling):
                    delta=(D(size)-ask.get(p,0))*p
                    added+=max(delta,0)
                    removed+=max(-delta,0)
                    if p in buys and t-buys[p]<=S:
                        linked+=max(delta,0)
        apply(bid,x["bids"])
        apply(ask,x["asks"])
        if not bid or not ask or not floor<=max(bid)<min(ask)<=ceiling:
            raise ValueError("Invalid depth boundary")
        if t>=entry-2*S:
            marks.append((t,x["timestamp"],sorted((p,q) for p,q in bid.items() if p>=floor)[::-1],
                          sorted((p,q) for p,q in ask.items() if p<=ceiling)))
    def at(target):
        state=next((m for m in reversed(marks) if m[0]<=target),None)
        if state is None or not 0<=target-state[1]<=2*S:
            raise ValueError("Missing or stale state")
        return state
    start=at(entry)
    outcomes={}
    for h in (10,30,60):
        stop=entry+h*S
        final=at(stop)
        fill=estimate(start[3],final[2],250,rule)
        trail=[estimate(start[3],m[2],250,rule) for m in marks
               if start[0]<=m[0]<=stop and 0<=m[0]-m[1]<=2*S]
        pnl=[r["net_bp"] for r in trail if "net_bp" in r]
        outcomes[h]=dict(**fill,marks=len(pnl),mfe=max([0]+pnl),mae=min([0]+pnl),
                         state_age_ms=(stop-final[1])/1e6)
    return dict(updates=applied,trade_count=len(seen),buy_eur=bought,sell_eur=sold,
                added=added,removed=removed,linked=linked,entry_age_ms=(entry-start[1])/1e6,
                outcomes=outcomes)


def study(messages,rules):
    results={}
    for k in ASSETS:
        try:
            results[k]=replay(messages,k,rules[k])
        except (ValueError,KeyError,ArithmeticError) as e:
            results[k]=dict(rejected=str(e))
    return json.loads(json.dumps(results,default=str))


if __name__=="__main__":
    path=Path(sys.argv[1])
    raw=path.read_bytes()
    messages=[json.loads(line) for line in raw.splitlines()]
    rules={r["market"]:r for r in read(Path(sys.argv[2]),"markets")["data"] if r["market"] in ASSETS}
    plan=dict(file=path.name,sha=hashlib.sha256(raw).hexdigest(),rules=rules,
              protocol=Path("STREAM.md").read_text(),code=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(digest(plan))
    result=register("registry",plan,lambda:study(messages,rules))
    for k,r in result.items():
        print(k,r.get("rejected",r.get("updates")))
