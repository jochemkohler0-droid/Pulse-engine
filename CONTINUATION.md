# Autonomous research record

Keep PR 1 open on research/historical-foundation. Development only. Read
PROTOCOL.md, FOLLOWUP.md, PHASE3.md and REVIEW.md. Preserve the existing
branch and registry. Public Bitvavo EUR spot only. No funds, credentials,
paid services, scheduled Actions, deployment or holdout access.

## Fixed secondary screen

The screen reuses the already explored Phase 2 week. A rolling 60-minute
cooldown starts with a signal even if it misses. BTC requires six contiguous
bars. Compression includes the signal bar. Report simulated changes as
percent of EUR 1000 after dust impairment.

| Screen | Signals | Base entries | Optimistic | Base | Conservative | Extreme |
|---|---:|---:|---:|---:|---:|---:|
| Compression breakout |68|41|−3.2080|−4.5858|−6.8683|−3.7336|
| Reversal |12|5|−1.2992|−1.1447|−1.6610|−1.0264|
| Relative volume |819|372|−40.2039|−51.8352|−70.6260|−46.0981|
| BTC lag |5|2|0.0326|0.0060|−0.0379|0.0267|

Two entries and EUR 0.06 simulated base profit with a sign reversal under
higher costs cannot support a lead/lag claim. Reject promotion of every
screen. The volume hypothesis loses even after adding back EUR 172.47 in
base dust marks. The week cannot rule out every strategy. Full results
in registry/1a66f6c3bc1073b7cea551418c5c2d2c483379f7589db020857db3063df05e6d.
Local regression suite passed 51 tests.

## Prospective cohort

Use one capture per eligible research run, at most 30 total including the
first record. Before collecting, verify local cohort files match the remote
branch. Skip if fewer than six hours since the last attempt. Use
python -m pulse.capture then python -m pulse.cohort CAPTURE_ID with the
numeric directory name. Keep the compact cohort JSON in Git. Keep raw pages
local. The collector uses 16 public calls before retries and about 650 kB
per capture in the pilot. Record partial or invalid data as rejected.
Require 45–75 seconds between paired snapshots. Count rejections toward
the fixed limit. Do not review interim aggregate outcomes.

At 30 records run aggregate on all records. Audit stratum coverage, failures,
clock drift, temporal dependence, spreads, size sensitivity and unmatched
groups. Keep results descriptive. Do not assume the small sample supplies
500 independent trials. Continue bounded development on viable remaining
hypotheses under the protocol. Without evidence of an exploitable edge do
not progress to paper trading. Record abandoned ideas and unresolved
limitations. Never automatically merge, unlock test data or deploy.

## Separate extension follow-up

Keep cohort unchanged. See DEC21-PM.md and STREAM.md. After each panel
has matured for 24 hours plus eight minutes, run python -m pulse.mature
with the corresponding numeric ID 1797824804833948633 or 1797864416013669347
once, checking registry first. Report missingness, capacity, signal
contrasts and proxy limitations. Raw files are local. No test access.

Include the December 22 panel 1797904005464030665 under the same delayed rule. The standalone 13 December pilot tape audit is complete. See DEC22.md.

December 21 morning panel 1797824804833948633 completed both delayed
and trade checks in DEC22-NOON.md. Do not rerun. The December 22 late panel 1797983188473088770 completed both checks and sale timing in DEC26.md. All five delayed panels are complete. Do not repeat.

December 21 afternoon 1797864416013669347 completed both checks. See DEC22-LATE.md.
Wait until 24h plus eight minutes for each remaining panel. Attempt 22 recorded.

December 22 morning and noon checks completed including sale timing. See DEC23-PM.md.
Attempt 23 rejected before markets response. Check public network access before starting the next capture. Preserve the six-hour minimum.

Attempt 24 recorded December 26. Preflight public time with approved network access before attempt 25. Preserve six-hour spacing and blind through 30. See DEC26.md.

Attempt 25 recorded December 26 afternoon. See DEC26-PM.md. Preflight public time before attempt 26 and keep cohort sealed through 30.

Attempt 26 recorded. Preflight public time before 27. Preserve six-hour spacing and blindness through 30. DEC27-PLAN.md stream_exit completed 1798062385541017794. For 1798260375527331131, 1798299984671544815 and 1798339565495974177 run python -m pulse.stream_exit ID once each after entry plus 24h08m, checking registry first. See DEC27.md.

December 26 morning stream_exit 1798260375527331131 completed. Remaining DEC27-PLAN.md IDs 1798299984671544815 and 1798339565495974177, once each after maturity.

Attempt 27 recorded, see DEC27-PM.md. Preflight before attempt 28, six hours minimum. Keep cohort sealed through 30.

Attempt 28 recorded. Preflight before 29. Keep six-hour minimum and seal through 30. December 26 afternoon stream_exit completed. Only 1798339565495974177 remains under DEC27-PLAN.md after 24h08m from entry. Check registry first. See DEC28.md.

Attempt 29 recorded. All DEC27-PLAN.md sale checks completed. Preflight before 30 and respect six hours minimum. After the final attempt follow ENDPOINT-NOTES.md and the original protocol. pulse.cohort prints aggregate automatically on append at 30. Preserve that output. Never replace failures.

CLOSED. The prospective 30-attempt cohort is complete. Do not append or rerun aggregate. See ENDPOINT.md. All DEC27-PLAN.md checks are complete. Next follow BREADTH.md exactly. Entry book receipt 1798498063109384497 ns. Check registry first. If eligible run python -m pulse.breadth exit once with approved network access, verify hashes, register comparison against frozen registry 14a831c0. Outside the 6–16 hour window record missing. Do not replace or rerank.

BREADTH.md pair closed. Do not repeat. New DEPTH-PAIR.md entry f94ee5f0 complete. Check registry and source hashes. On first eligible run 2026-12-29 15:48:14 UTC through 2026-12-30 01:48:13 UTC run python -m pulse.depth_pair exit once with approved public network. Verify individual elapsed times. Register evaluation against frozen selection, all 30 results and missing exits. If expired record missing. See DEC29.md.

Original DEPTH-PAIR closed. See DEC29-EVENING.md. Only REPLICATION.md entry bbe1f56c is pending. Check registry and hashes first. Run python -m pulse.replication exit once on first eligible run December 30 02:48:32–12:48:31 UTC with approved public access. Then python -m pulse.replication evaluate and report concentration and all coverage. If expired record missing. No repeat or reranking.

Replication closed. See DEC30.md. FOUR-SLOT.md period 1 entry 131d7615 complete. Check hashes and registry. First eligible run Dec 30 13:48:11–23:48:10 UTC use python -m pulse.four_slot 1 exit with approved public access then python -m pulse.four_slot 1 evaluate. Its groups are six-name reference only. Use first two per band for four-slot analysis with actual rounded cash residuals. On subsequent runs collect period 2 and 3 under the same frozen plan, separate entry and exit runs. Preserve failures, no replacements, no new schedules.

FOUR-SLOT period 1 closed. See DEC30-EVENING.md. Next run check hashes, registry and public time, then python -m pulse.four_slot 2 entry once. On a separate run 6–16 hours after last receipt collect 2 exit and run 2 evaluate then python -m pulse.slot_cash 2. Same sequence for period 3. Preserve failed or expired periods. At endpoint use slot_cash ledgers, not six-name reference groups, with unchanged FOUR-SLOT.md rules. No new jobs.

## Parallel historical momentum work (owner-approved December 31)

Follow the H-MOM-0/1/2 addendum in PROTOCOL.md alongside all existing frozen FOUR-SLOT legs. Time-sensitive prospective entries/exits have priority. Do not reopen ENDPOINT. Initial bounded hourly coverage probe is recorded in HISTORICAL-MOMENTUM-FEASIBILITY.md; inspect results and do not duplicate that run. Reuse known development data where available. Before broader price collection verify existing holdout boundaries and point-in-time market eligibility, explicitly register safe dates, coverage and free capacity; never access locked dates. Start 90-day development acquisition in checkpointed batches when feasible and expand toward 365 only after coverage/capacity is established. Report historical and prospective work separately. No new scheduled jobs, budget changes, deployment, merge or paper/live promotion.

FOUR-SLOT period 2 entry 5f1b73ef verified. First eligible run Dec 31 22:47:25 through Jan 1 08:47:24 UTC use python -m pulse.four_slot 2 exit once after registry, hashes and time preflight. Then python -m pulse.four_slot 2 evaluate and python -m pulse.slot_cash 2. Preserve expired windows. Historical track: read DEC31-PM.md and HMOM90.md. Conditional plan fcdd4717. No historical acquisition until old exclusion dates and storage or absence confirmed. No repeat of H-MOM-0 probe.

Period 2 closed (JAN01.md). Next separate run after time and registry preflight use python -m pulse.four_slot 3 entry once per FOUR-SLOT.md. H-MOM remains blocked per DEC31-PM.md. Do not repeat metadata audit 7407f22d.

Period 3 entry 935983ec verified. Read JAN01-PM.md. First eligible existing run Jan 1 20:47:15 to Jan 2 06:47:14 UTC after time and hash checks use python -m pulse.four_slot 3 exit once, then python -m pulse.four_slot 3 evaluate and python -m pulse.slot_cash 3. Preserve missed windows. Complete FOUR-SLOT.md endpoint sensitivities. H-MOM conditional per HMOM90.md.

FOUR-SLOT complete, do not repeat. Read JAN02.md. H-MOM conditional per HMOM90.md. Check for authoritative legacy boundaries before acquisition. While blocked prioritize fresh prospective public flow observations under a separate preregistration after reviewing prior closed studies. Never reopen cohorts.

January 2 12:45 UTC. Executor unavailable before public clock check. No pending legs. Read registry/FLOW-LONG-01/plan.md before next prospective run. Verify endpoints and test collector offline before first request, freeze code hashes. Historical restrictions unchanged. Sync these connector-only additions into the local workspace without overwriting edits.
