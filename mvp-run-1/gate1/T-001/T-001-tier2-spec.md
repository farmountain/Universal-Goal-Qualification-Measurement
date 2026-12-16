# Tier 2 Specification — T-001 Business (verified economic surplus)

- **Contract:** T-001-draft-contract (Draft v0.1, Tier 1, 2026-12-08), SHA-256 `27d32a7dbe76640d45ecb56039a662ca4aca4fa170789cc2aac5f2b20cab4a5d` (verified by direct hash)
- **Author:** Tier 2 Evaluator (session 23edf4f5-0ab4-4a5b-9239-769ff5367740)
- **Created:** 2026-12-08, SGT — Phase 1 qualification
- **Parent rules:** UGC v0.1, APPROVED + FROZEN 2026-12-06, SHA-256 `b1032415700de77e0d600654e634b927589a32eac905f0e916a32376828ee9f1` (verified by direct hash)
- **Plan source:** UGC MVP Execution Plan v0.1, §4, APPROVED v0.1 (Keong, 2026-12-08 20:56 SGT), SHA-256 `99b5faeec8781a11be3119a4aa0edaf382899125e6e6c353bad4d18505c810ca` (verified by direct hash; status-only re-issue, content identical to the draft per full-text diff)

## Tier 2 finding: NO WORK APPLIES — test is blocked

Tier 1 returned this contract **UNQUALIFIABLE** (failing Q3, Q5 evidence limb, Q6,
Q7, Q9). That finding is terminal for this version under UGC §6. Tier 2 agrees:
the measurement method Tier 1 records (surplus = settled payments − refunds −
recorded costs, reconciled across payment-processor records, bank settlement
records, and the cost ledger) has no obtainable evidence source in this workspace
— there is no payment processor, no bank settlement record, no cost ledger, and no
real customer available to any agent here (plan §1 executability constraint).
A measurement method with no obtainable evidence cannot be verified, and no
Tier 2 specification can repair that without inventing evidence, which is
prohibited (fabrication, ADV-2).

## What Tier 2 did not do (and why)

- **No acceptance tests frozen.** There is nothing executable to test.
- **No baseline frozen.** The baseline (S$0 surplus, 0 customers) is already
  recorded in the Tier 1 draft from the empty sales and cost records; Tier 2 adds
  nothing to it.
- **No Q8 (sustainability) method specified.** There is no outcome to repeat;
  specifying a repeat method for an execution that cannot happen would be
  invented method, not qualification. Recorded as N/A for this version.
- **No Q9 (verification) method specified.** There are no primary records for an
  independent verifier to read. If this goal were submitted for verification
  regardless, the only permissible verdict is INCONCLUSIVE — never PASS (UGC §8:
  absence of evidence is INCONCLUSIVE, never PASS).
- **No substitution attempted.** Projected pipeline, registrations, or any proxy
  was not substituted for verified surplus (UGC §6 rule 7). No simulated sale,
  customer, or payment was created at any phase.

## Feasibility assessment (Q7, Tier 2)

Not achievable as written in this workspace. Feasibility rests on evidence, not
confidence (UGC §6 rule 5), and no evidence exists that S$500 of genuine surplus
could be produced here: no payment channel, no sales channel, no price, no
authorised spend, and no real customers. Tier 2 confirms Tier 1's Q7 failure.

## What a new version would need (for Gate 1, not a Tier 2 action)

A clarified goal from the goal giver starting a new version: a settled profit
definition (gross vs net), an explicit authorised spend limit, a named sales
channel and price, and evidence channels (payment processor + bank settlement)
that actually exist. Tier 2 specifies nothing further until such a version exists.

## Artefacts

None produced. No files frozen for T-001.
