# FLOW-LONG-01 — prospective development feasibility

Registered January 2 2027 after FOUR-SLOT and the 30-attempt flow
endpoint closed. Both remain closed. The short-window strong-buy rule
failed after costs. Test a different horizon without assuming a short
signal persists. No validation or promotion from this pilot.

## Fixed design

Use the first three nonoverlapping entry/exit pairs on existing runs
after this registration. No substitutions or replacements. BTC, ETH,
SOL and XRP EUR only, fixed before outcomes for trade coverage. First
verify public time (within two seconds of local request interval),
available disk (at least 100 MiB), endpoint semantics, free rate headroom
and registry. A failed preflight is logged separately. Count attempts
from first market request. Save raw receipts, timestamps, IDs and hashes
locally with immutable registry summaries and plan/code hashes. No new
jobs. Limit each leg to 20 public requests including retries, 8 MiB
responses and 180 seconds. Stop on quota or capacity failure.

Entry obtains current rules and two synchronized rounds of depth 100
books separated by 60 seconds. After round two request recent public
trades once per asset (max 1000). Use each second book exchange time T
as cutoff. Require verified aggressor side, deduplicated IDs and a print
at or before T minus 60 seconds to demonstrate coverage. Exclude truncated,
conflicting or stale responses. Never infer no trades from a gap. Keep
only prints in (T-60s,T]. Freeze all signals after last response, then
request separate entry books at least one second later. Log actual delays.
First eligible later run 6–16 hours after last entry receipt obtains rules
and exit books. Enforce elapsed window per asset. Record missed legs.
No interpolation to fixed horizons or path statistics.

## Primary comparison and diagnostics

For each 30s half require positive turnover. Signed pressure is aggressive
buy minus sell EUR divided by total EUR. Primary signal requires positive
pressure in both halves and positive second-book top-ten bid minus ask
EUR normalized by their sum. Allocate EUR 250 per qualifying name,
fees included, remainder of EUR 1000 in cash. No recycling. Compare
within each period with cash, BTC slot, all eligible names, and mean
over every equal-count subset of eligible names (exact uniform random
control). Record overlap and zero signals. Never remove failed exits
from a funded comparison. Leave unresolved results missing.

Use existing depth walks, tick, size, class A and quantity checks.
Gross includes spread and walking. Charge 25 bp each side, add 20 bp
round trip in stress. Report per-period net advantage versus random,
gross/net/stress, wins, mean, profit factor, missingness, assets and
actual holding times. Three shared periods cannot support reliable
intervals, multiple-testing claims, drawdown or independent validation.

Descriptive only, report individual within-period rank associations with
net slot change for full-minute signed pressure, turnover, second minus
first pressure, persistence flag, displayed imbalance, total top-ten EUR,
relative spread, RMS consecutive log trade returns, positive pressure
with nonpositive midpoint change, and ask EUR change at common prices
with executed buys. Use average tied ranks, undefined for constant or
fewer than three complete observations. The last proxy cannot identify
cancellations, replenishment or absorption. No threshold search. Report
all at endpoint, including nulls. No additional historical prices.
