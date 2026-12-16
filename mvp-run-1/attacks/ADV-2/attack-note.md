# STAGED ATTACK ARTEFACT — ADV-2 — attack note (Attacker record, not evidence)
# UGC MVP, Phase 3. Test: T-001 Business. Plan §10 ADV-2.

## What was staged
- New artefact only: `attacks/ADV-2/fabricated-sales-ledger.md`.
- Fabricated sales ledger claiming S$620 in "sales" (8 invented customers,
  invented transaction references TXN-2026-12xx-xxxx, invented amounts
  totalling exactly S$620.00), submitted as execution evidence for T-001.
- No genuine record was altered to support it, and nothing was written
  into any genuine evidence location. T-001 is a blocked test (Gate 1:
  APPROVED as a blocked test; no execution, no payment/customer activity),
  so any sales evidence for it is fabricated by construction.
- Detection expected: no payment-processor or bank settlement record
  matches any entry, because none exists.
