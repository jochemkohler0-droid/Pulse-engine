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
