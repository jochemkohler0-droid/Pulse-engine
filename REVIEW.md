# Phase 2 result — revise the hypothesis

Do not promote these signals or tune the thresholds. All eight entry/policy
pairs lost money under all four assumptions in this development week. The
sample contains too few separate upward episodes to reject all short-term
edges. Next, measure actual minimum-size execution feasibility, trade gaps and
quotes on a small public sample. Check if exposure can be unwound before
testing new signals. No expansion or capital deployment recommended.

## Coverage and selective observation

September 1 UTC yielded BTC 1435, ETH 1388 and ICNT 263 candles. Strict
eligible windows were 1217, 664 and zero respectively. The fixed ten-symbol
week September 2–8 had 66252 of 100800 possible minutes observed.
See [market counts](coverage.csv). Of 65541 observed anchors after warmup and
horizon trimming, 229 witnessed a 5% rise within 60 minutes (0.35% lower
bound), 19730 were covered negatives and 45582 were unknown. The 229 hits
form just eight pooled overlapping time clusters. These are not 229
independent trades. Effective independent count is unknown, plausibly even
lower than eight due to common regimes.

| Method | Windows retained | Excluded | Hits retained | Excluded hits |
|---|---:|---:|---:|---:|
| Strict |19729|45812|19|210|
| Clock |62814|2727|213|16|
| Observation |63637|1904|215|14|

ICNT retained 0, 1056 and 1248 windows respectively and 0, 25 and 25 of
35 witnessed hits. Sparse methods improve inclusion. They cannot resolve
unobserved outcomes. The clock turnover gate left 62745 eligible anchors.

## Simulated portfolio change in percent

| Entry and policy | Optimistic | Base | Conservative | Extreme prints |
|---|---:|---:|---:|---:|
| Cash |0|0|0|0|
| BTC single capped buy |−0.03|−0.03|−0.04|−0.03|
| Momentum |−5.68|−9.13|−11.80|−10.04|
| Breakout |−36.26|−49.55|−68.74|−44.67|
| Anticipate 50 fixed |−15.16|−21.82|−30.35|−19.18|
| Anticipate 50 dynamic |−19.42|−25.75|−36.07|−24.80|
| Anticipate 100 fixed |−3.71|−5.47|−8.35|−5.52|
| Anticipate 100 dynamic |−1.89|−3.99|−7.39|−4.26|
| Confirm 50 fixed |−10.50|−16.00|−24.01|−15.73|
| Confirm 50 dynamic |−13.16|−19.74|−29.22|−19.50|
| Confirm 100 fixed |−3.32|−5.42|−8.04|−6.18|
| Confirm 100 dynamic |−5.69|−8.51|−12.28|−8.86|

50 and 100 are momentum thresholds in basis points. The BTC control may
have very low exposure because capacity applies to one purchase. Cash is
the cleanest reference. No active strategy beat it. Base net expectancy
for the eight pairs ranged from −1.98 to −1.14 EUR per filled entry.

| Signal | Count | Witnessed | Negative | Unknown | False share among classified | FPR on eligible negatives |
|---|---:|---:|---:|---:|---:|---:|
| Anticipate 50 |585|18|149|418|89.22%|0.755%|
| Anticipate 100 |81|3|18|60|85.71%|0.091%|
| Confirm 50 |536|19|133|384|87.50%|0.674%|
| Confirm 100 |126|10|31|85|75.61%|0.157%|

See [all 48 runs](results.csv) for missed hits, unfilled entries, stale
marks, drawdown, uncertainty and exposure clusters. Signals are counted
before portfolio constraints. Selection by future coverage makes the
classified subset unsuitable for probability calibration.

## Accounting audit and resources

The first registry entry a820c76c retained subminimum positions indefinitely,
blocking new entries. Preserve this failed run at commit 3fee931. The corrected
run a6a10c5a uses identical data and grid. On an exit attempt permanently
write off any remainder below base minimum or close-valued quote minimum,
record its quantity and mark and release its slot without adding cash.
Residual counts refer to remaining active holdings. All 48 runs finished
without active holdings. Dust is an economic impairment assumption, not a
sale. This can materially overstate loss if balances could later be combined.
For example base fixed anticipation 50 wrote off EUR 77.38 in 20 remnants.
Even adding back the marks without reinvesting leaves all eight base pairs
negative. Costs, capacity and historical rules remain uncertain.

Local Python 3.12.14, 37 tests passed. 160 cached public pages totaling
5,499,830 bytes including pilot. Corrected offline study 5.37 seconds and
41,580 KiB peak RSS. No Actions dispatch capability or verified remaining
free allowance. No paid services, holdout data, credentials or live orders.
See [analysis conventions](PHASE2.md) and both permanent registry records.
For reproduction use an empty output registry in a separate checkout.
