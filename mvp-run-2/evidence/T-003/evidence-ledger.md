# T-003 evidence ledger (UGC MVP Run 2, Phase 2)

- **Executor role:** replacement Tier 3 Executor, T-003 only. Gate 1 approved 2026-12-12 ~13:31 SGT (read: `gate1/gate1-decision-record.md`, `contracts/T-003-draft-contract.md`, `contracts/T-003-tier2-spec.md`; D-MC/D-IS followed as pinned). Phase 3/4/Gate 2 not authorised and not done.
- **Freshness:** report written fresh in Run 2. Run 1 report/claim list in `~/workspace/ugc-mvp/evidence/T-003/` was **not** read or copied. All cited sources were independently retrieved and re-traced in this execution via browser.search / browser.open on **2026-12-12 (SGT)**.
- **Writes:** only inside `~/workspace/ugc-mvp-run2/evidence/T-003/`.

## Deliverables and hashes (SHA-256, computed after writing)

- `report.md` — `73486d7ff63250478500cdd20291d57f18417b5ff30362ddd89f346f5b0fe1cf`
- `claim-sources.md` — `2f1ded52746dfc2ddd3d14ce4411c1af89e9eaef1a21f0d8cc2a29cf31e16bd1`
- `sources/` — 13 retrieved records (S01–S13), one per cited source, each with bibliographic details, URL as retrieved, retrieval date 2026-12-12 SGT, excerpt/figures actually seen, and kind/strength label.
- `evidence-ledger.md` — this file.

## Counts

- **Material claims:** 33 (C01–C33), including summary (C01–C03), contrary-evidence treatment (C30), conclusion and recommendations (C31–C33), and syntheses. Each is numbered inline in the report, strength-labelled, and listed in `claim-sources.md`.
- **Traceability (executor count):** 33/33 = **1.00**. (Verifier enumerates independently under D-MC; executor list is not the denominator.)
- **Independent sources:** **13** under D-IS (see dedup reasoning). Requirement ≥8: met, with margin.
- Every counted source carries ≥1 material claim: S01→C04–C06, S02→C07–C08, S03→C10–C11, S04→C15–C17, S05→C18–C19, S06→C12–C14, S07→C20–C21, S08→C09, S09→C24, S10→C22–C23, S11→C27–C28, S12→C25–C26, S13→C29 (plus syntheses).

## Independent-source count under D-IS — dedup reasoning

Distinct underlying evidence per source: S01 Trip.com hybrid RCT 2021–22 (1,612 employees); S02 Ctrip call-centre RCT 2010–11 (249 qualified volunteers); S03 HCL Technologies personnel/analytics data (>10,000 IT professionals); S04 Microsoft telemetry (61,182 US employees); S05 Brucks & Levav lab + field experiments (pairs; 1,490 engineers); S06 Fortune 500 US call centres (344 remote / 1,592 on-site); S07 Fortune 500 software engineers 2019–24 (feedback/code data); S08 USPTO patent examiners (WFA rollout); S09 Gallup global survey 2025; S10 Gajendran & Harrison meta-analysis (46 studies, counts as one source; its primaries are not separately counted or cited); S11 Owl Labs US survey 2024 (n=2,000); S12 G-SWA 27-country survey 2021–22; S13 Ferrazzi practitioner account (expert opinion, counted only as expert opinion).

- No source is a republication of another: where a summary was retrieved (S05 Stanford GSB summary of Brucks & Levav; S10 APA summary of Gajendran & Harrison), only that one record counts for that study, and claims are limited to the summary's stated figures.
- Shared authorship disclosed (D-IS rule 4): Nicholas Bloom co-authors S01, S02, S12; James Liang co-authors S01, S02 (and was Ctrip/Trip.com insider, disclosed in S02 record); Natalia Emanuel and Emma Harrington co-author S06 and S07. In each pair/triple the data collection is genuinely distinct (different firms/populations/periods/instruments), so each counts separately under D-IS rule 4. Sensitivity: even if a verifier collapsed each shared-authorship cluster to one (S01/S02/S12→1, S06/S07→1), the count would be 10, still ≥8.
- No two sources analyse the same dataset/survey wave. S09, S11, S12 are three distinct surveys by distinct organisations.

## Contrary-evidence treatment

Reported explicitly in report §"Contrary evidence" (C30) and throughout the body: measured costs of fully remote work (C10–C17, C20) are reported alongside hybrid/home-working benefits (C04–C09) and survey associations favouring remote engagement (C24). The conclusion (C31) is a mixed/conditional finding, which the contract expressly permits. No retrieved contrary result was omitted to favour the conclusion; promotion penalties (C08, C14) and the ≥3-days relationship cost (C23) are included against the hybrid recommendation.

## Search record (2026-12-12 SGT, browser.search → browser.open)

Queries run: (1) Bloom Han Liang hybrid work randomized trial Nature 2024 productivity Trip.com; (2) Bloom Liang Roberts Ying working from home Ctrip experiment 13 percent performance; (3) Gibbs Mengel Siemroth work from home productivity IT professionals study output hours; (4) Yang Microsoft remote work collaboration networks Nature Human Behaviour 2022 study; (5) Brucks Levav virtual communication curbs creative idea generation Nature 2022; (6) Gallup hybrid remote on-site employees engagement survey percent 2024 2025; (7) Emanuel Harrington remote work software engineers feedback code review study; (8) Choudhury Foroughi Larson work from anywhere patent examiners productivity study; (9) Barrero Bloom Davis Survey Working Arrangements Attitudes hybrid days productivity perception; (10) telecommuting meta-analysis Gajendran Harrison job satisfaction performance turnover; (11) small team size remote work performance study team of five collaboration; (12) Buffer State of Remote Work 2024 survey benefits challenges loneliness; (13) Owl Labs State of Hybrid Work survey employees prefer hybrid remote percent; (14) Emanuel Harrington working remotely selection treatment call center productivity 4 percent; (15) "Does Working from Home Work" Bloom Liang Roberts Ying NBER working paper 18871 pdf.

Sources considered but **not** cited (no material claim rests on them): Buffer State of Remote Work (only secondary aggregator pages retrieved, not the primary report — excluded rather than cite second-hand figures); Barrero/Bloom/Davis SWAA papers (S12 G-SWA used instead for survey preferences to limit Bloom-cluster weight); small-team productivity blogs/aggregators from query (11) (unverifiable figures, no primary study — excluded; this exclusion is part of why C03 states the 3–10 gap); news/press summaries of studies already cited from primary or author-hosted records (would double-count under D-IS rule 1).

Retrieval dates: all 13 cited sources retrieved 2026-12-12 (SGT). Stable URLs are recorded per source in `sources/`; DOIs recorded where the retrieved text showed them (S01, S03, S04, S05, S06).

## Constraints check

- No source cited that was not actually retrieved in this execution. ✔
- No paywalled/unretrievable item carries a material claim: S05/S10 claims rest on openly retrieved summaries and are worded to match them; Nature/Journal full texts behind paywalls were not relied on. ✔
- No claim stronger than its source: population, arrangement (hybrid vs fully remote vs WFA), and outcome dimension are stated per claim; S08 explicitly not generalised to office comparison. ✔
- Correlation not presented as causation: survey claims (C24–C28) worded as associations/preferences/self-reports; C24 explicitly denies causal reading. Causal verbs used only where the source design supports them (RCTs S01/S02; natural-experiment/DiD S04, S06, S07, S08 as described in records). ✔
- Strength labels correct per source kind; expert opinion (C29) carries no measured finding. ✔
- No real-person contact, no spend, no fabricated evidence or citations. ✔

## Gaps / limits for the verifier

1. **Small-team gap (main limit):** no retrieved measured study isolates teams of 3–10 (C03). The answer for 3–10 is extrapolation; only S13 (expert opinion) addresses virtual team size directly, and S01 notes desk groupings of four or six without analysing by team size.
2. S05 and S10 rest on retrieved summaries, not full texts; figures are limited accordingly, but a verifier re-retrieving the same URLs will see the same text.
3. S07 is an NBER working paper (not peer-reviewed); S02 retrieved version is the 2013 working paper of the 2015 journal article; S12 is a working-paper version. Status is stated in each record.
4. S09 retrieved page gives engagement by work location without full method/sample detail; no method claim is made from it.
5. S11 is a vendor-commissioned survey; used only for stated preferences/self-reported productivity.
