# Phase 3 — public liquidity pilot

## Design

Fixed sample of one symbol per Phase 2 activity group. BTC, LINK and ICNT
cover high, medium and low observed minute frequency. Their current activity
can differ. Collect three public 100-level books per symbol, polling rounds
60 seconds apart. Before each of the first two books, fetch the most recent
500 public trades. Save the exchange nanosecond book timestamp, trade times
in milliseconds, local request and receipt times, raw payload and checksum.
The collector reads current markets once. No account endpoint or order client.

Run from the root with Python 3.11+.

    python -m unittest discover
    python -m pulse.capture
    python -m pulse.depth data/phase3/<capture-id> > replay.csv

Use the directory printed by capture. Budget 16 public calls before bounded
retries. Do not schedule. Keep raw pages outside Git. A new capture is a new
experiment. The manifest identifies this run for local replay.

## Estimands

Measure observed taker buy and sell EUR turnover in the 60 seconds before
trade response receipt. Deduplicate IDs. Imbalance equals buy minus sell
divided by their sum. Undefined without volume. A tape reaching before the
window does not establish completeness. HTTP lag can hide recent trades.
Reject mismatched markets, nonpositive or unsorted depth, crossed books,
books more than five seconds old and reversed receipt/exchange ordering.

For each budget sweep asks from best outward with fees inside the budget.
Round units down to the market quantity precision. Test sale of the same
units against both the simultaneous bid ladder and the next observed one.
Apply current market minima on each side and Category A initial taker
fees of 25 bp per side as in EVIDENCE.md. Require at least 99.9% entry
budget use and full exit depth. Do not extrapolate beyond 100 levels.
Report gross and fee-adjusted changes in basis points on deployed cost.
Static results isolate displayed friction. Delayed results also include
price movement. Spreads and book walking are already embedded in VWAP.

This is conditional on displayed orders remaining available. Unseen
cancellations, routing latency, replenishment and own impact can invalidate
fills. Each size is an alternative, never simultaneous capital. Adjacent
observations share books. No significance tests or strategy promotion.

## Results on 2026-12-13 UTC

16 successful public responses plus plan, 649949 bytes locally. Nine books,
six trade responses and one market list. 46 local tests passed. The two
intervals per symbol lasted 54.70 to 60.75 seconds. All 24 alternative
budget cases had sufficient displayed depth for both exit conventions.
None of the delayed cases covered the assumed fees. Results below are
ranges over the two observations, in basis points except imbalance.

| Market | Spread | Flow imbalance in order | Static cost EUR 1000 | Delayed net change EUR 1000 |
|---|---:|---:|---:|---:|
| BTC |0.222–0.223|−0.7298, −0.2963|50.097–50.601|−55.028 to −46.553|
| LINK |2.523–2.525|−0.8490, +1.0000|55.245–55.557|−60.907 to −57.246|
| ICNT |6.674–9.513|+0.7081, +0.9856|78.936–80.256|−50.987 to −13.837|

ICNT displayed enough depth at these instants despite sparse historical
candles. Its static cost at EUR 50 was 66.777–68.982 bp. Strong observed
buy flow preceded positive gross changes but no net gains. Two adjacent
intervals cannot measure predictive value or characterize exits during
accelerations. Do not recalibrate historical costs from these observations.

Next test a fixed set of separated observation windows across times of day,
recording pre-signal flow and comparing strong imbalance to contemporaneous
neutral controls at equal size. Require coverage and timing checks before
classifying any missing tape as inactive. Keep the validation holdout closed.

[All estimates](phase3.csv) · [Capture hashes](phase3-manifest.json)

See [new public observations and duration checks](OBSERVATIONS.md) for the 21 December extension. The original pilot above remains unchanged.
