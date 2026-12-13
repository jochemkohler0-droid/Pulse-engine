# Pulse Engine

Public Bitvavo EUR spot research with Python 3.11+ and the standard library.
There is no trading client, credential handling, scheduled task or promotion path.

Run from the repository root.

    python3 -m unittest discover -v
    python3 -m pulse.probe

The optional probe reads markets and six public one-hour slices. It saves raw
responses under data/raw and prints market, age in days, exclusive end in UTC
milliseconds, observed count, unknown minutes and normalized SHA-256.
Use a fresh root for independent reacquisition. Never commit data.
The manual Actions job defaults to offline tests. Check remaining free minutes
and a zero spending cap before dispatch. Runner files expire with the job.

See [architecture and protocol](PROTOCOL.md) and [evidence](EVIDENCE.md).
No strategy has been validated.

## Phase 2

Read [pilot findings](REVIEW.md) and [the fixed study design](PHASE2.md).
These supersede the original simulation defaults. All studied entry policies
lost money on development data. No independent validation or promotion.

## Phase 3

[Public order book and trade flow pilot](PHASE3.md) with bounded offline replay.
