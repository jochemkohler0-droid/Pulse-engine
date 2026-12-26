# Separate development study of displayed and executed liquidity

Freeze before sampling. Keep the original 30-capture cohort sealed. Use ETH,
SOL and XRP from the earlier high activity group for a separate public
snapshot panel. No ICNT pilot reuse. One batch, EUR 250 per alternative.
Take a reference book, wait approximately 30 seconds, sample trades then
a signal book, and use separate later books for entry and exits around
10, 30, 60 and 300 seconds. Record actual delays. Accept timing deviations
up to 5 seconds. Report all assets and horizons, no winning-rule selection.
Measure longer paths from completed minute candles in a later run after
24 hours. Treat those as price proxies only, never reconstruct quote fills.

Use signed taker EUR imbalance, total turnover, change in signed EUR flow
between half minutes, positive flow in both halves, top ten book imbalance,
two-sided EUR depth, spread, trade return dispersion, flow-price divergence,
and ask depth change despite buying. Last measure is a proxy confounded by
cancellations and price shifts. No queue attribution. Compare each binary
screen and joint positive flow and bid pressure to all eligible observations
and seeded equal-count random draws. EUR 10000 turnover, EUR 25000 total
depth, 5 bp spread, 5 bp return RMS, 0.2 bid and 0.7 taker imbalance cutoffs.
Use complete observed tape start coverage and five trades minimum.
Report descriptive results only. One shared time cluster prevents inference.

## Exploratory amendment before viewing returns

After seeing 1, 0 and 1 trades respectively in the minute, retain the
one-minute primary screen with zero eligible assets. Also calculate the
same fixed flags using a five-minute tape and equal 150-second halves.
This is a coverage-driven exploratory comparison. Replenishment proxy still
uses only buys after the reference book. Use seed 7 without replacement
from eligible observations including possible overlap. Stress adds 10 bp
per side. Net excursions include the entry liquidation mark and zero.
Report sample extrema only. All tests in this batch share one time cluster.
