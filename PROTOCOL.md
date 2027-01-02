# Architecture and research protocol v1

## Boundaries

1. Historical ingestion uses pulse.data.collect(root, symbol, start, end).
   Request completed UTC half-open days in stable increments. Two 720-minute
   pages leave room for inclusive end behavior. Reuse verified pages, including
   sparse pages, after interruption. Single writer per directory. Archive a
   fresh version for corrections. A 429 with a long wait aborts the batch.
2. Future realtime ingestion must persist exchange time with explicit units,
   local receipt time, sequence, channel and payload. On heartbeat loss, stale
   quotes or sequence gaps suspend signals, reconnect with backoff, resnapshot
   and replay from a verified checkpoint. No continuous Actions service.
3. Keep raw JSON pages immutable and derived tables under derived/<dataset hash>.
   Archive market snapshots by observation time. Validate price ranges,
   volume, minute boundaries and duplicate agreement. Missing timestamps remain
   unknown unless complete independent trade coverage establishes no trades.
   Never interpolate. Hashes identify content and do not authenticate the source.
4. Pass completed bars as market -> open timestamp -> Bar to research.features.
   Context uses only contemporaneously available symbols. Close times volume
   approximates turnover. Expansion compares recent and prior return dispersion.
   Require contiguous history. Log coverage attrition by symbol and regime.
5. research.labels measures first high and low crossings of 5/10/20/30 percent
   from the anchor close over 1/5/15/30/60 subsequent minutes. study samples
   features 1/5/15/30/60 minutes before the anchor, not before a selected peak.
   Censor incomplete windows. Include both directions, failed breakouts and
   negatives. event_rates spaces anchors per stratum. Compare conditional and
   unconditional rates. Cluster across symbols by shared time before inference.
6. research.signals supplies frozen breakout, anticipation, continuation,
   volume, squeeze and reversal screens. Combine with + for conjunction.
   Compare BTC/ETH lead-lag using lagged returns in later work. Order imbalance,
   trade intensity, aggressive volume and announcement hypotheses require
   verified as-of archives with original publication and receipt timestamps.
7. simulation.fill applies adverse high/low, adverse tick rounding and a
   full-minute capacity cap of 1% of volume. Per side assume 20 bp half-spread,
   15 bp slippage and 30 bp impact plus 25 bp taker fee. These are stress
   assumptions. No maker queue evidence. Never credit maker fills. Use Rules
   from a matching market snapshot or explicitly mark historical assumptions.
   Respect both minima and quantity decimals. Floating point is research only.
8. experiment.compare runs a frozen grid on small partitions. Use variants
   cash, bitcoin, momentum, breakout, random and preregistered combinations.
   Random draws match momentum signal count across eligible pairs before fills.
   Report missed entries and partial exits. BTC holds a single capacity-limited
   purchase. Compare open positions on marked equity only, separately from
   realized returns. No liquidation assumption. Keep all registry directories
   in version control including failed runs. Never overwrite a plan.
9. validation.folds and experiment.walk_forward implement expanding development
   and disjoint validation windows. Feed only physically isolated pre-test
   data. No test reader. A caller-supplied boundary is not access control.
10. simulation.simulate starts with EUR 1,000 cash, ranks ties alphabetically
    in the grid and shares cash over 1/2/4 slots. Optional volatility sizing
    leaves cash idle. Supply frozen correlation groups for one position per
    group. Decisions after minute t execute no earlier than t+2 minutes from
    its open. Missing entries expire. Exit triggers after entry use lows for
    fixed stops and closes for targets, trailing and time exits. Both triggers
    lead to the same delayed adverse fill. Retry exit residuals. Do not recycle
    same-bar proceeds. Stale marks can understate risk. Reject unresolved
    holdings for realized-performance claims.
11. Future paper trading consumes replayable public events and validated,
    versioned strategies in isolated champion and challenger ledgers.
12. Performance monitoring compares realized costs, drift and data gaps against
    frozen expectations. Archive every challenger. No automatic promotion.
13. Future live execution is an absent adapter. No keys, orders, deposits,
    leverage, derivatives, shorts or runtime enable flag.

## Validation contract

Before examining outcomes, commit an experiment plan specifying universe,
as-of eligibility, UTC boundaries, code revision, hashes, seeds, hypotheses,
parameter grid, cost scenarios, primary metric and rejection rules. Proposed
90-day split is 54 days development, 18 validation and 18 separately locked.
Do not assign the availability probe as a test sample. Extend history if
necessary. Current listings induce survivorship bias. Seek dated listing and
delisting records and quantify missing and censored observations. Without
those records restrict conclusions to observed survivors.

Use half-open windows and purge at least the longest outcome or holding span
including latency. Embargo at least one such span between scored windows.
Increase buffers for overlapping exposure. Exclude unresolved positions from
acceptance, disclose them and never silently drop losses. Reset state per fold.
Freeze variants before validation. Keep the final holdout physically separate
until the protocol, execution calibration and selection rule are frozen and
independently reviewed. Evaluate once. Changes require new unseen evidence.

Compare paired net portfolio returns against all five controls. Bootstrap
synchronized time blocks longer than dependence, check multiple block sizes
and report 95% intervals. Apply Holm at family alpha .05 over all attempted
hypotheses including failures. Inspect development decay, adjacent parameters,
1.5x and 2x execution friction, latency and capacity stress, volatility,
liquidity, weekend and broad market regimes. Report results without the five
best trades. Count independent exposure clusters, never raw fills.

Require positive net out-of-sample performance, profit factor >= 1.5, at least
500 sufficiently independent test trades, drawdown <= 20%, robust stressed
results across regimes, no exceptional-trade dependence and corrected evidence
against chance. Insufficient evidence fails promotion. Require independent
validation before paper use, then convincing realtime paper evidence, safety
tests and explicit owner approval before any live work. Never relax gates.


## Historical momentum research addendum — 2026-12-31

Owner-approved expansion, development-only until every existing validation gate
is met. This adds a parallel track; it does not replace the live public-data
research or alter FOUR-SLOT.md, ENDPOINT.md, existing experiment records,
locked partitions, risk limits or no-trading controls. Read CONTINUATION.md
and check pending prospective legs first each run. Never reopen the closed
30-attempt cohort. Do not start new scheduled jobs or paid infrastructure.

### H-MOM-0: feasibility before outcomes
Target 90 calendar days of eligible history first; extend toward 365 only
if free API/runtime/disk capacity and genuinely as-of coverage permit.
Identify existing locked date ranges and physical storage before requesting
ANY historical price data; if boundaries cannot be verified, stop price
acquisition and resolve/document the blocker. Keep prior development data
labeled as such; never relabel viewed outcomes as unseen. Freeze UTC dates,
warm-up, universe rule, candle interval, pagination, cost scenarios,
hypothesis grid, seeds, split and scoring in a new registry plan before
examining returns. No existing holdout reads, even for coverage.

Preflight public time, documented supported candle intervals and limits,
dated market listings/delistings/rules and available historical OHLCV.
Look for legitimate public free archives if necessary. Begin with a small
development-only coverage probe (at most 3 known markets, 3 separated
completed days, 12 pages and 10 minutes), only after safe dates are known.
Record actual bytes, missing bars, observed dates, response codes, rate-limit
budget, elapsed time and source fingerprints; use immutable checkpoints,
bounded rate-limited batches, restartable writes and local raw storage only.
Prefer verified hourly OHLCV for broad ranking and multi-hour returns,
with minute data selectively for execution/coverage checks. Do not assume
higher-interval volume or completeness; validate schema, UTC alignment,
positive prices and volume, duplicates and gaps. No missing-bar interpolation.
Do not infer historical depth, spreads, fills or trading status from candles.
Before expanding estimate requests, disk, duration and remaining confirmed
free capacity; abort on unavailable authorization, unexpected charges,
long rate limits, inadequate coverage or unavailable executor. No API keys,
paid services, new Actions jobs or external deployment. A current list of
markets is NOT a historical universe.

### H-MOM-1: fixed historical strategy and comparisons
Primary development hypothesis: relative 24-hour strength among the
30 most liquid eligible Bitvavo EUR spot markets as of each decision predicts
returns over roughly 12 hours. Rank on completed prior 24h return, liquidity
by observed rolling prior 24h EUR turnover (close times base volume is a
labeled proxy if quote volume is absent). Reconstruct eligibility using dated
listing/delisting/status and rule records available at each decision; include
failed/delisted assets when historically eligible, never use today's winners
or future availability to select historical assets. Record missing/uncertain
status and excluded counts. If reliable point-in-time coverage is unavailable,
run a clearly labeled survivor-only development feasibility study of a
predeclared subset, not a universe-wide or validation claim; quantify coverage
and do not silently substitute today's 30 names. Require enough known eligible
assets to form the 30-name universe; skip incomplete decisions and report why.

At each decision form two equal turnover bands of 15, select the two highest
momentum ranks in each (ties by market ID). Four equal cash allocations including
entry costs, total initial EUR 1,000; share cash across positions, no leverage,
shorts, reinvestment within a holding period or overlapping capital use.
Cash residuals and missing/partial fills explicit. Freeze primary decision
clock and execution delay before outcomes; use only completed candles known
at decision, enter at a later observed price, exit only at/after the time
target with realistic delay, capacity and adverse cost. Never use signal
bar close as a fill or a later high as a sale. Track unresolved exits with
conservative marks and no fictitious cash. Respect verified historical minima
and tick/size rules, or label conservative proxies and disallow promotion
if essential metadata unavailable. No maker discounts without queue evidence.

Predeclare secondary lookbacks 1/4/12/24/48h and holds 4/8/12/24/48h,
one fixed primary 24h/12h combination, identical eligible clock across
comparisons where possible, report all 25 combinations including failures.
Use independent portfolios for variants, not additive allocations.
Base and stress costs anchored in PHASE2.md, calibrated only with prior
prospective quote evidence; use adverse spread/slippage/impact and applicable
taker fees (document as historical assumptions when not verified), capacity
sensitivity (e.g. 1% of observed volume), 1.5x and 2x execution friction,
latency sensitivity, no exact fill claims from candle proxies. Report cost
break-even. Compare cash, BTC buy-and-hold, equal-weight eligible universe/
bands, seed-fixed matched random four-name selections, and a simple
momentum baseline under equivalent execution timing, cash and cost rules.
Report all controls and net excess returns, not just gross market direction.

### H-MOM-2: integrity, evaluation and stop/go
Use the existing chronological 60/20/20 protocol when a new eligible
90–365-day dataset can be safely physically partitioned; determine exact
dates before collection. Newly reserved validation/test data must not be
viewed during development. Existing locked holdout remains immutable and
unread. Purge/embargo at least longest lookback/holding span plus latency,
handle exposure overlaps, use expanding walk-forward on development and
freeze model/selection before separate validation; no automatic opening of
any holdout. Keep all attempted variants, Holm correction and synchronized
time-block uncertainty as in original contract. Do not tune on test results.
If available data are too sparse, stop at descriptive feasibility rather
than shortening requirements or cherry-picking periods.

Report gross/net/stress portfolio return, drawdown with stale-mark caveats,
profit factor, expectancy, win rate, turnover, exposure, cash utilization,
data coverage, rejected/missed/partial/unresolved trades and independent
time clusters. Predefine market regimes using only trailing BTC returns
and volatility at decision (rising/falling/sideways thresholds frozen in
registry; report liquidity and weekend sensitivity). Compare against controls
within regimes and report robustness without BANANA, without largest single
winner and five best trades, leave-one-asset/day/block-out, concentration
and parameter stability. Keep failed hypotheses. Report actual dates,
data sources, proxy limits and available vs missing evidence.

Unchanged gate: positive net out-of-sample, profit factor >= 1.5, at
least 500 sufficiently independent test trades, drawdown <= 20%, robust
stressed and regime results, corrected evidence against chance and no
exceptional-trade dependence. Historical estimates cannot establish
execution; complete current FOUR-SLOT prospective measurements in parallel
under their frozen instructions, then validate promising frozen candidates
with new live public observations. No paper promotion without independent
validation; no real capital, live orders, keys, deployment or merge. Budget
EUR 0; ask owner only for genuine blockers or a material decision.

### Initial feasibility status (31 December 2026)
Repository audit: existing minute collector supports completed one-day
windows, 720-minute pages, immutable hashes and bounded retries; broader
hourly ingestion and point-in-time metadata have not been verified. Fixed
30-attempt orderflow cohort closed; FOUR-SLOT period 1 net -EUR 0.49 versus
control +EUR 22.20, period 2 not started at latest DEC31.md preflight failure.
Current assistant workspace is separate from the automation's executor and
contains no checked-out research repo or retained raw tapes. Do not treat
this audit as a new backtest or market observation. Next action: bounded
network/date/universe feasibility check, then freeze H-MOM registry plan
before acquiring a permissible development sample.
