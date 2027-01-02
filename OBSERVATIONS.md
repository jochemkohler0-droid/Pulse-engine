# Public observations and development evidence, 21 December 2026 UTC

## Where the records went

PHASE3.md and phase3.csv are the 13 December pilot. The subsequent
prospective observations went into separate timestamped cohort JSON files
on the unmerged development branch. The filenames are local start times
in Unix nanoseconds. The first 17 files matched GitHub before this run.
Attempt 18 added nine distinct public books from 03:46:20.935 through
03:48:22.148 and six tape responses with 59 distinct trade IDs in their
one-minute windows. The outcome comparison stays sealed until attempt 30.
This is intermittent sampling with large unobserved gaps between batches.

## Historical duration check

No new historical downloads. See LONGER.md and the complete registry
record a714b29446bdfca30b7be4b3d7e110d8d9f624a487ceed17930e95fdccc8f2f8.
Gross price moves on all 18 anchors differ from gross moves on the subset
that could accommodate EUR 250 under the 1% volume cap. Mean bp per case.

| Duration | All gross | Supported | Supported gross | Base net | Net wins |
|---|---:|---:|---:|---:|---:|
| 1 min |−1.24|2|−13.38|−93.03|0|
| 5 min |−3.17|0|NA|NA|NA|
| 15 min |7.36|0|NA|NA|NA|
| 30 min |−13.69|2|−89.45|−168.50|0|
| 1 h |−16.79|1|−270.87|−348.50|0|
| 4 h |19.58|1|627.74|542.97|1|
| 24 h |73.49|1|558.92|474.68|1|

Both positive longer results come from the same XRP entry on 3 September.
All capacity-supported observations came from just two XRP entry dates.
The joint momentum and turnover rule and momentum alone had identical
supported outcomes. Their random controls also included the second eligible
date at 1 and 30 minutes. Reject selecting a preferred duration from these
results. The volume cap may overstate constraints, while OHLCV may miss
severe spread and impact costs. No independent confidence claim.

## Operational limits

Local free space exceeded 7 GB. The bounded extension used 25 public REST
responses, plus a short WebSocket subscription test and a 90-second feed.
The [public channel documentation](https://docs.bitvavo.com/docs/websocket-api/)
lists trade and book subscriptions. An optional websockets 16 client was
already installed. There is no durable process between runs. A free public
feed still needs a running host, reconnect and resynchronization logic and
retention controls. Existing owned hardware could supply that if available.
No host was provisioned, no recurring service added, and remaining Actions
allowance is unverified. The default sandbox blocks external traffic.
Approved bounded network access worked. REST snapshots and local offline
replay remain the simplest alternatives.

The stream from 03:49:52.855 to 03:51:22.715 delivered 2485 distinct
market/nonce book updates and 23 distinct market/trade IDs. No visible nonce
discontinuities. Median receipt minus exchange timestamps were 55–56 ms per
asset, including clock offset. These are updates, not independent snapshots.
The reference book was not synchronized to these nonces, so no reconstructed
fills or attribution of executions to individual resting orders. See ws-audit.json.

## Separate public extension

21 new books from 03:46:48.377 to 03:52:27.745 UTC. The five-minute
lookbacks contained 72 trades including two in the final minute. Keep
these separate from the WebSocket sample and sealed panel. Decision receipt
to entry snapshot was 3.99–6.58 seconds. All EUR 250 displayed sweeps
completed. Mean bp including book walking before and after fees below.

| Exit | Gross | Net expectancy | Stress | Mean sampled MAE |
|---|---:|---:|---:|---:|
| 10 s |−1.62|−51.49|−71.49|−51.67|
| 30 s |−2.34|−52.20|−72.20|−52.32|
| 60 s |−1.69|−51.55|−71.55|−53.15|
| 300 s |2.08|−47.81|−67.81|−53.15|

Zero net wins of three at each horizon. Mean sampled net MFE including
zero was zero. Intra-window extrema unknown. No primary eligible assets.
Exploratory five-minute turnover, tight spread and depth flags selected
everyone. Joint, bid pressure and high volatility selected nobody.
Strong buying, persistence and divergence each selected XRP with −50.67 bp
at 300 seconds versus −44.65 bp random. Acceleration selected ETH with
−48.11 bp versus −44.65 bp. Refill proxy −49.39 versus −46.38 bp.
Do not promote any screen. One shared time cluster, low volatility flags
and sparse one-minute trading preclude confidence intervals or useful
multiple-testing inference. Registry 97287cfea7e877995a43720ac4d9289b77e9f1558c5ca35ee4d03725bac1946a
contains all contrasts. 56 local tests passed. They check software only.
Next preserve the fixed cohort and pair these entries with later completed
candles after 24 hours, retaining missing endpoints and distinguishing
price-only checks from depth estimates. No test data or trading access.

[21 December afternoon replication and synchronized stream](DEC21-PM.md)

[22 December stream and longer exit audit](DEC22.md)

[22 December noon replication and delayed outcomes](DEC22-NOON.md)

[22 December late replication and sale timing](DEC22-LATE.md)

[23 December outage and permutation check](DEC23.md)

[December 23 evening stream and delayed checks](DEC23-PM.md)

[December 24 delayed controls and outage](DEC24.md)

[December 24 evening short-horizon cost check](DEC24-PM.md)

[December 25 exit proxy agreement and runtime status](DEC25.md)

[December 25 evening pressure persistence](DEC25-PM.md)

[December 26 recovery and delayed evidence](DEC26.md)

[December 26 afternoon stream and depth persistence](DEC26-PM.md)

[December 27 early stream and executed sale checks](DEC27.md)

[December 27 afternoon observations and delay sensitivity](DEC27-PM.md)

[December 28 early observations and matched controls](DEC28.md)

[December 28 midday and final delayed volume audit](DEC28-NOON.md)

[Fixed 30-attempt endpoint and new cross-section](ENDPOINT.md)

[December 29 frozen momentum comparison and new depth sample](DEC29.md)

[December 29 evening depth comparison and concentration](DEC29-EVENING.md)

[December 30 momentum replication and four-position plan](DEC30.md)

[December 30 four-slot period one](DEC30-EVENING.md)

[December 31 preflight outage and accounting check](DEC31.md)

[December 31 period two and historical boundary audit](DEC31-PM.md)

January 1 UTC. See JAN01.md for period 2 exit and historical rule audit.

January 1 PM UTC. See JAN01-PM.md for period 3 entry and timing.

January 2 UTC. FOUR-SLOT closed. See JAN02.md and registry 782e2470.

January 2 12:45 UTC. Cloud executor configuration capability query failed and command execution returned environment unavailable before public clock check. Zero observations or historical bars. No outcome or attempt. Last successful exit January 2 01:46 UTC, see JAN02.md. GitHub available for [prospective registration](registry/FLOW-LONG-01/plan.md) only. No verified free continuous host or Actions allowance. Existing bounded runs remain the collection route. No new evidence for legacy exclusion dates in PR discussion.
