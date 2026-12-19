"""Small in-memory development experiments. Inputs must be prepartitioned."""
import random
from dataclasses import asdict
from itertools import product

from .data import digest, M
from .sample import START, DAY

DEV_END = START + 8*DAY
from .research import features, signals
from .simulation import simulate
from .validation import register


def compare(panel, rules, bounds, registry, revision, scenarios, variants, seed=7):
    start, end = bounds
    if not start < end <= DEV_END or any(not start <= t < end for bars in panel.values() for t in bars):
        raise ValueError("Partition violation")
    fingerprint = digest({k: sorted(v.values()) for k,v in panel.items()})
    times = sorted({t for bars in panel.values() for t in bars})
    observed = [(t, k, f) for t in times for k in sorted(panel)
                if (f := features(panel, k, t))]
    rng = random.Random(seed)
    count = sum("momentum" in signals(f) for _,_,f in observed)
    controls = set(rng.sample(range(len(observed)), count))
    for variant, slots, cost in product(variants, (1,2,4), scenarios):
        orders = {}
        for i, (t, k, f) in enumerate(observed):
            if (i in controls if variant == "random" else
                    set(variant.split("+")) <= signals(f)):
                orders.setdefault(t, []).append((k, f["volatility"]))
        options = {}
        if variant == "bitcoin":
            orders = {start: [("BTC-EUR", 0)]}
            options = dict(holding=float("inf"), stop=1, target=float("inf"))
            if slots != 1:
                continue
        plan = dict(dataset=fingerprint, bounds=bounds, revision=revision, seed=seed,
                    rules={k: asdict(v) for k,v in rules.items()},
                    costs=asdict(cost), slots=slots, variant=variant)
        yield plan, register(registry, plan, lambda: simulate(
            panel, rules, orders, slots, cost, start=start, end=end, **options))


def walk_forward(panel, rules, schedule, locked, registry, revision, scenarios, variants):
    """Fixed grid. Freeze variants before evaluating any validation window."""
    if locked > DEV_END or any(t >= locked for series in panel.values() for t in series):
        raise ValueError("Locked observations forbidden")
    last = None
    for train, validation in schedule:
        if train[1]+60*M > validation[0] or (last and last+60*M > validation[0]):
            raise ValueError("Insufficient purge or embargo")
        last = validation[1]
        if train[1] > validation[0] or validation[1] > locked:
            raise ValueError("Invalid split")
        for stage, bounds in (("development", train), ("validation", validation)):
            subset = {k: {t:b for t,b in v.items() if bounds[0] <= t < bounds[1]}
                      for k,v in panel.items()}
            for plan, ledger in compare(subset, rules, bounds, registry, revision,
                                        scenarios, variants):
                yield stage, plan, ledger
