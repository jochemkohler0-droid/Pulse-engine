# Development pilot plan

Freeze before weekly download. September 1 2026 UTC pilot and classification,
September 2–8 UTC development only. No validation or test access. Convenience
sample in pulse.sample fixed by name for benchmark, original case, large and
smaller assets before seeing weekly returns. Retain every symbol. Group by
pilot observed minutes (high >=1200, medium >=480, low otherwise). No population
inference. Local cap 160 pages including pilot, 10 minutes acquisition plus
last in-flight day, no paid resources. Expected below 15 MB raw.

Primary descriptive label is a witnessed 5% high within 60 minutes after an
observed close. Only complete negatives are certain. Count unknown outcomes,
overlaps and missed hits. Compare strict, clock (12/61) and observation
(12 observations in 60 minutes) features with a common 60-minute warmup.
Trade clock signals only, require EUR 1000 proxy turnover in window.
Anticipate within 1% below prior observed high or confirm above it, positive
momentum over last five clock minutes >=0.5% or 1%. Compare two paired
policies (15 min, 3% stop, 5% target, fixed size versus 30 min, 2% stop,
4% target, 2% trail, dynamic size and momentum exit). Two slots. Include
cash, BTC, momentum and breakout controls. Four execution assumptions.
Report every configuration. Descriptive only, no winner selection.

## Analysis conventions

This pilot supersedes the original cost and coverage defaults in PROTOCOL.md.
Run python -m pulse.sample first. After checking resources run
python -m pulse.sample week then python -m pulse.pilot in a clean checkout.
The acquisition reuses pilot pages. The offline pilot requires all checkpoints,
registers the complete grid before calculating outcomes and refuses duplicates.
Preserve existing registry entries when replaying in a separate working directory.
Normalized day hashes, source hashes and the exact rules snapshot identify inputs.
Rules are contemporary category A proxies, not verified historical minima.

Windows end on an observed bar and start only after an hour of warmup.
Reserve 60 minutes at the end for labels. Mask values 1, 0 and -1 denote
observed, independently confirmed no trade and unknown. No trade tape was
available. Age measures minutes since the last observed bar, not exact trade
time. trade_activity accepts verified tapes only. Clock momentum uses the
earliest observed close in the preceding five minutes, requiring at least
one. Observation momentum spans five observations with a 60-minute cap.
Distance uses the prior observed high. No imputed prices, trades or volume.
Volume times close is only a turnover proxy. Strict and observation methods
are coverage comparisons. Use clock for the strategy screen.

coverage.csv gives observed minutes of 10080, anchor counts and retained
windows and hits per method. Subtract retained from anchors or hits to obtain
exclusions. Unknown outcomes can include missed hits. results.csv reports
false_share among classified signals and fpr among fully observed negative
eligible anchors. Both are vulnerable to differential censoring. missed_hits
counts all witnessed anchors without a signal including ineligible ones.
Do not interpret the high as an attainable sale. Entry clusters and event
clusters pool overlapping 60-minute windows across assets. Treat these as
upper bounds on independent episodes. Even nonoverlapping blocks can correlate.

Rank higher observed momentum first, then symbol. Use two equal cash slots
or scale the budget by min(1, 1% / RMS observed return). Avoid simultaneous
reuse of sales. Deterioration means a lower close than exactly five minutes
ago when observed. Timed exit after holding plus two bars. Stop and target
signals use low and close respectively, then wait two bars. Entries expire
on missing bars. Exits retry. Freeze entries and force sales throughout the
last ten minutes per a predetermined schedule. Retain every residual including
dust. Report stale position-minutes, marked equity, marked peak drawdown,
cash-only floor with all residuals written off, and final net return only
when flat. EUR per entry divides realized portfolio P&L by all filled entries
when flat. BTC uses one initial delayed purchase with the same capacity,
fees, and final exit window. It can leave idle cash.

Per side charge 25 bp taker at the verified category A initial tier.
Use the delayed bar open as first observed trade proxy with estimated
half-spread/slippage/impact in bp of 0/0/0 optimistic, 5/5/5 base and
15/10/15 conservative. Stress substitutes adverse high/low for all three.
It need not be costlier in quiet bars. No maker discounts or additional
spread on extreme prints. All scenarios round against us and cap fills at
1% of observed bar volume, a post-signal capacity approximation. No historical
quotes support exact cost estimates. A one-minute gap after a signal closes
allows processing time. An open is not a guaranteed executable quote.

daily_low and daily_high give descriptive percentile limits for mean daily
marked EUR P&L using 500 resamples of overlapping two-day blocks, seed 7.
Seven days cannot support calibrated inference. No null tests, ranking for
promotion or significance claims. Reserve Holm adjustment across the full
attempt family for independent validation. Exit retries can outlast nominal
holds. Require flat books and separate partitions before scoring folds.
The fixed development reader stops at September 9 UTC. No holdout reader.
