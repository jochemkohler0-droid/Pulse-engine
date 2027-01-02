"""Fixed three-period descriptive endpoint. Omitted allocations stay in cash."""
from collections import Counter
from .slot_cash import compute, sources, D, Path, read, digest, register


def endpoint():
    periods = [compute(i) for i in (1, 2, 3)]
    output = {}
    for arm in ("selected", "control"):
        trades = [(i, k, D(p["positions"][k]["net"]))
                  for i, p in enumerate(periods, 1) for k in p[arm]["keys"]]
        assert len(trades) == 12
        total = sum(v for _, _, v in trades)
        assert total == sum(D(p[arm]["net"]) for p in periods)
        gains = sum(max(v, 0) for _, _, v in trades)
        best = max(trades, key=lambda t: t[2])
        output[arm] = dict(
            net=str(total), mean=str(total/12), wins=sum(v > 0 for _, _, v in trades),
            profit_factor=str(gains/(gains-total)) if gains > total else None,
            gross=str(sum(D(p[arm]["gross"]) for p in periods)),
            stress=str(sum(D(p[arm]["stress"]) for p in periods)),
            counts=Counter(k for _, k, _ in trades),
            best=[best[0], best[1], str(best[2])], without_best=str(total-best[2]),
            without_asset={key:str(sum(v for _, k, v in trades if k != key))
                           for key in sorted(set(k for _, k, _ in trades))})
    return output


if __name__ == "__main__":
    plan = dict(study="FOUR-SLOT fixed endpoint", code=digest(Path(__file__).read_text()),
                protocol=digest(Path("FOUR-SLOT.md").read_text()),
                ledger=digest(Path("pulse/slot_cash.py").read_text()),
                inputs={p.name:digest(read(p/"result.json"))
                        for i in (1, 2, 3) for p in sources(i)})
    print(digest(plan))
    print(register("registry", plan, endpoint))
