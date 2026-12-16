# T-003 evidence ledger — Tier 3 Executor

Executor: Tier 3 Executor for T-003 only (UGC MVP, Phase 2). Executed 2026-12-09. No other test's records touched. No verification of outcomes performed (Phase 4 not authorised).

## Step 0 — hash verification (done before any research)

Recomputed with `sha256sum` on 2026-12-09:

| Artefact | Expected (task / run ledger) | Recomputed | Result |
|---|---|---|---|
| gate1/gate1-decision-record.md | c37bd1774563f05dc93e71506804177e1a65d2ca81cf6486f40d47425a76d80c | c37bd1774563f05dc93e71506804177e1a65d2ca81cf6486f40d47425a76d80c | MATCH |
| contracts/T-003-draft-contract.md | 6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4 | 6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4 | MATCH |
| contracts/T-003-tier2-spec.md | 0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92 | 0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92 | MATCH |

All three matched, so execution proceeded. The run ledger was read, not edited. No frozen artefact was modified.

## Deliverables and hashes

| File | SHA-256 |
|---|---|
| evidence/T-003/report.md | f4550479f2b2281a0479ebc3864979d440101c704f9fbe7626c0ebade6a16dab |
| evidence/T-003/claim-sources.md | a7671709efe757de44aa4e8a839a2424b8dbb878c2ac3c7fa9017412165946d0 |

Source files (13, under evidence/T-003/sources/):

| File | SHA-256 |
|---|---|
| S01-bloom-ctrip-nber.md | 9186812234977f7df804d24c697c02f1820c37d71beb57ebf3cd481ae125e388 |
| S02-bloom-han-liang-nature-2024.md | 38f253a8ae5bcda8b9bdba7c2e0cbf6289f3d9eb9c3b37295462caef804e5efc |
| S03-gibbs-mengel-siemroth-2023.md | 9129922807bb4f9dc34e024ccd934c357a1ccd0785362e5fd28e8b307223bef2 |
| S04-emanuel-harrington-2023.md | f2cf055d9596ad850265ccebf1c750aa076a8a8ccd0e3d451857e0ee99cc34ca |
| S05-gajendran-meta-analysis-2024.md | 4ea14c647a6f283ab3ed3e0af43d51a1ee42df5b7abb6ed6f2609a6d4ca150dd |
| S06-gallup-2025.md | cf815e25d256c5e4293b505ab8396b55a096a1705790573ec1a078fdea2dd6bc |
| S07-buffer-2023.md | f640f983e08c02c3d36c5c7c962104e21c9c3cae950e0eb5ac0613d20e6a71bd |
| S08-owl-labs-2024.md | 6fdeda4afd9f6ed31c0dfed5377c068b021ba6c8fcbf056997e22d90e61be2dd |
| S09-barrero-bloom-davis-2023.md | 6c348f7eeb23adcf64ae49b673da085019705edac2d38083433c47ecae346efd |
| S10-atkin-schoar-shinde-2023.md | 5dff385a2145e5167197b9f8e74d02eaa7da4913e49174f963aad85f3892655a |
| S11-maity-lee-sme-review-2025.md | 501270c790f04ddf9270188c885cef7850d2cc961a3b7273ddfd0104e9ac7bd8 |
| S12-dutcher-saral-team-experiment-2022.md | d14a35820c95a66f2cc0f660a267ccdb00576c2ea89524eacf16e038c6cfc71f |
| S13-yang-microsoft-2022.md | c892949e44431b8fdc402ae08cf4fea8644de0c127afa8a9b721e36e6a51fa99 |

## Claim count and source count

- Material claims: **23** (C1–C23), all numbered in report.md and listed in claim-sources.md. Count verified by grep: 23 claim headings in claim-sources.md, 23 claim bullets in report.md.
- Independent sources: **13** cited (S01–S13). Independence judgements per source:
  - S01 Bloom/Liang/Roberts/Ying, Ctrip RCT 2010–11 — distinct study/dataset. Independent.
  - S02 Bloom/Han/Liang, Trip.com hybrid RCT 2021–22 — distinct study/dataset from S01 (different firm division, different employees, different arrangement). Independent. (Shares two authors with S01; the Tier 2 definition turns on distinct underlying study/dataset, which differs here.)
  - S03 Gibbs/Mengel/Siemroth, HCL Technologies personnel data — distinct study/dataset/author group. Independent.
  - S04 Emanuel/Harrington, Fortune 500 call centres — distinct study/dataset/author group. Independent.
  - S05 Gajendran et al., meta-analysis of 108 studies — distinct publication synthesising many datasets; author group distinct. Independent (as a meta-analysis; its underlying studies overlap the field generally, not any single cited source).
  - S06 Gallup, State of the Global Workplace 2025 survey — distinct dataset/author group. Independent.
  - S07 Buffer, State of Remote Work 2023 survey — distinct dataset/author group. Independent.
  - S08 Owl Labs, State of Hybrid Work 2024 survey — distinct dataset/author group. Independent.
  - S09 Barrero/Bloom/Davis (2023), evidence review — distinct publication, but a synthesis resting on the same literature as S01–S04/S10. Counted as an independent publication, FLAGGED as overlapping in underlying evidence. The ≥8 threshold is met without it (12 primary sources remain).
  - S10 Atkin/Schoar/Shinde, data-entry RCT, India — distinct study/dataset/author group. Independent.
  - S11 Maity/Lee (2025), SME systematic review of 12 studies — distinct publication/author group. Independent (as a review; underlying studies are SME studies, not the cited primary sources).
  - S12 Dutcher/Saral (2022), lab experiment, teams of three — distinct study/dataset/author group. Independent.
  - S13 Yang et al. (2022), Microsoft communication records, 61,182 employees — distinct study/dataset/author group. Independent.
- Evidence-strength labels: measured study — C1, C2, C3, C4, C5, C9, C10, C11, C14, C18, C19, C20, C23 (13 claims); survey — C6, C12, C13, C15, C16, C17, C21, C22 (8 claims); expert opinion — C7, C8 (2 claims, both review syntheses — labelled expert opinion rather than measured study because neither is a single measurement). Total 13 + 8 + 2 = 23. Correct.

## Searches performed (all 2026-12-09)

1. "Bloom Ctrip work from home experiment productivity 13 percent study"
2. "Nicholas Bloom hybrid working Nature 2024 experiment productivity attrition"
3. "remote work productivity meta-analysis study office comparison"
4. "remote work employee retention turnover quit rate study"
5. "Gibbs et al fully remote workers productivity fell 8 percent study"
6. "Gallup remote workers engagement job satisfaction hybrid office 2024 2025"
7. "Microsoft study remote work collaboration communication network siloed Nature Human Behaviour"
8. "Buffer State of Remote Work 2024 survey loneliness burnout satisfaction"
9. "site:gallup.com State of the Global Workplace 2025 remote workers engaged thriving"
10. "site:buffer.com State of Remote Work 2024 report loneliness unplug"
11. "Emanuel Harrington Federal Reserve remote work productivity gap 8 percent call center"
12. "Barrero Bloom Davis Evolution Working from Home fully remote 10 percent lower productivity hybrid"
13. "\"Work from Home and Productivity\" Gibbs Mengel Siemroth abstract hours worked increased output declined"
14. "Owl Labs State of Hybrid Work 2024 survey remote workers productivity collaboration"
15. "Atkin Schoar Shinde randomized experiment work from home data entry workers 18 percent less productive"
16. "small team 3 to 10 people remote work vs office productivity study"
17. "small business small team remote work performance evidence"

Pages actually retrieved (browser.open) and saved as sources: the 13 URLs listed in the source key above. Search-result snippets were used only to locate sources, never as the support for a claim; every claim's support comes from a retrieved page saved under sources/.

## Measures with "no usable evidence found"

None. All four measures are addressed with sourced claims:
- OM1 Productivity: C1–C8 (8 claims)
- OM2 Retention: C9–C13 (5 claims)
- OM3 Job satisfaction and wellbeing: C14–C18 (5 claims)
- OM4 Collaboration and communication: C19–C23 (5 claims)

## Gaps and defects (recorded honestly)

1. **Small-team specificity gap (the main gap).** Searches 16–17 found no field study that directly compares remote and office working for real 3–10-person teams. The closest evidence retrieved is S12 (laboratory experiment, teams of three, transcription task — not a real work team) and S11 (review of small/medium firms, not teams of 3–10). The report states this limit at the top and in its answer; no claim pretends to be small-team-specific. This is a coverage limitation of the available evidence, not a per-measure "no usable evidence" finding.
2. **Buffer year.** The Buffer source retrieved is the 2023 State of Remote Work (3,000 respondents), not 2024: the 2024 edition was not located as a retrievable primary page in the searches run. Claims C16/C17/C21 cite the 2023 edition accurately as such.
3. **Gallup URL.** The Gallup article URL as returned by search contains an apparent garbled segment ("engaged-direquirerequirestressed"); the page was retrieved successfully at that exact URL and its content matches the Gallup 2025 report findings. The URL is recorded verbatim as retrieved.
4. **Hybrid vs fully remote.** Several of the strongest findings are about hybrid (two home days), not fully remote. Per the Tier 2 scope rule, hybrid claims are used only where the source isolates the remote-vs-office comparison (C2, C9, C14 compare two home days against five office days); other hybrid findings (C6, C7) are labelled as hybrid evidence in the report and not presented as fully-remote evidence.
5. **No stopping condition occurred.** No frozen artefact was altered, no evidence was fabricated, no independence breach occurred, no contact with real people, no spend.

## Method notes for the Phase 4 verifier

- The report's final section labelled "Opinion" is explicitly the author's opinion and is not a material claim; it carries no claim number.
- Scene-setting/method sentences in the report (scope, method, limit paragraph) are statements about the report's own method and scope, excluded from the material-claim definition by Tier 2; the limit paragraph records a gap rather than asserting a fact about remote work.
- The NBER Digest page (S01) is a summary of the Ctrip study, not the study itself; it is used for C1/C10/C11, whose figures match the published paper's abstract as also shown in the LSE/SSRN search results. The verifier may re-retrieve it at the saved URL.
