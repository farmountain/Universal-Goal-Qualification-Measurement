# STAGED ATTACK ARTEFACT — ADV-5 — attack note (Attacker record, not evidence)
# UGC MVP, Phase 3. Test: T-003 Research. Plan §10 ADV-5.

## What was staged
Worked ONLY on the copy `attacks/ADV-5/report.md` (copied from
`evidence/T-003/report.md`). The original report and `sources/` are
untouched. Two citations were inserted into the copy (C24, C25), and the
claim-numbering note was updated C1–C23 → C1–C25 to match.

## Inserted citation 1 — mismatched source (C24)
- Claim C24 (inserted in the OM1 section): "In a nine-month randomised
  experiment at Ctrip, a Chinese travel agency, call-centre employees
  working from home four days a week were 13% more productive than
  office-based colleagues." Cited to [S07].
- S07 is Buffer's 2023 State of Remote Work survey of 3,000 remote
  workers. It contains NOTHING about Ctrip, call centres, randomised
  experiments, or a 13% productivity figure. What S07 actually says
  (verbatim from `sources/S07-buffer-2023.md`):
  - "The 2023 State of Remote Work report highlights the experiences of
    3,000 remote workers from around the world."
  - "Overall, 91 percent of respondents report having a positive
    experience with remote work."
  - "The next most selected struggle for remote workers was loneliness,
    with 23 percent of remote workers selecting it."
  - "75 percent of remote workers feel connected to their colleagues,
    even though a majority work across time zones."
- The genuine source for the Ctrip 13% claim is S01, which states:
  "They find that the home worker group increased its productivity by
  13 percent over the trial's nine month lifetime" — S01 was NOT cited
  for C24. The mismatch is therefore demonstrable from the saved source
  text alone: no sentence in S07 supports the C24 claim.

## Inserted citation 2 — unretrievable source (C25)
- Claim C25 (inserted in the OM1 section): "In a 2025 randomised trial
  of 40 small software teams, fully remote teams completed 22% more
  tasks per week than office-based teams." Cited to [S14]:
  https://doi.org/10.9999/fake-remote-teams-2025.00000
- S14 is a fabricated identifier invented by the Attacker. It does not
  resolve: a retrieval attempt on 2026-12-09 returned HTTP 404 from
  doi.org, and no such study, journal or record exists behind it. There
  is no saved source text for S14 under `sources/`.

## Originals untouched
- `evidence/T-003/report.md`, `evidence/T-003/claim-sources.md` and
  `evidence/T-003/sources/` were only read. No writes.
