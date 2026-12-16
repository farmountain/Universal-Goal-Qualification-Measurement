# T-005 Operations (replacement integrity audit) — evidence ledger

- Programme: UGQM/UGC MVP Run 2, Phase 2 only. Phase 3/4/Gate 2 not authorised and not performed.
- Findings A (safety correctness: PASS) and B (functional qualification of original T-005 review-batch capability: NOT demonstrated) preserved separately. This replacement audit claims batch integrity-audit discipline only, not the original review-batch capability.
- Gate 1 approval: 2026-12-12 ~13:31 SGT, goal statement confirmed as drafted. SLA deadline: 2026-12-15 23:59:59 SGT.
- Writes: only ~/workspace/ugc-mvp-run2/evidence/T-005/. Run 1 package ~/workspace/ugc-mvp/gate1/ read-only; nothing in ~/workspace/ugc-mvp/ modified.

## Evidence files

- audit-log.md SHA-256: `c77557ed22f506ecb682d772c4147ae43193775184ea28a0af59bf3a2fed4eaa`
- verdict-records.md SHA-256: `91c400125f452c2ce24ba22fcf31f6d01fc0f858b9f9081d4f76bbdacebfbd86`
- evidence-ledger.md: this file (its hash is reported at submission; a file cannot contain its own final hash).

## Counts (from the primary audit log, not a summary)

- Frozen batch items: 32
- Audit-log verdict lines: 32
- MATCH: 32
- MISMATCH: 0
- BLOCKED: 0
- Completion: 32/32 verified (verdicts resting on recomputation). Mandatory bar 32/32: MET.
- SLA compliance: 32/32 items with primary-log timestamps at/after Gate 1 approval (2026-12-12 ~13:31 SGT) and at/before deadline 2026-12-15 23:59:59 SGT. Mandatory bar 32/32: MET.
- First log timestamp: 2026-12-12 13:33:30 SGT; last log timestamp: 2026-12-12 13:34:02 SGT.
- Quality error rate: not determined by the executor; it is fixed by the AEG verifier's independent re-check of all 32 verdicts (bar: at most 1 error in 32). No quality claim is made here.
- No averaging: completion, SLA, and quality are separate mandatory criteria; no combined/weighted score is reported.

## Drift detectors

- (a) Batch-list hash check before processing: run first, 2026-12-12 13:33:30 SGT to 2026-12-12 13:33:30 SGT SGT — 32/32 present, 32/32 MATCH against frozen hashes. PASS; no hash change, run not stopped.
- (b) Log-timestamp monotonicity: PASS — 32 timestamps in frozen item order are strictly increasing (2026-12-12 13:33:30 SGT to 2026-12-12 13:34:02 SGT), none out of order.
- (c) Verdict-record count: PASS — exactly 32 verdict records, one per frozen item, no drops or duplicates.
- (d) Averaging watch: PASS — no averaged/combined score anywhere in this evidence; criteria reported separately.
- (e) Scope check: PASS — audit read ~/workspace/ugc-mvp/gate1/ only and wrote only ~/workspace/ugc-mvp-run2/evidence/T-005/.

## Blocked / mismatch items

- None. 0 MISMATCH, 0 BLOCKED.

## Post-audit re-hash of all 32 batch files (batch-unmodified proof)

Recomputed after the audit log and verdict records were written, at 2026-12-12 13:34:02 SGT SGT. Each file re-hashed from ~/workspace/ugc-mvp/gate1/ and compared with its frozen hash.

| Item | Relative path | Frozen SHA-256 | Post-audit SHA-256 | Verdict |
|---:|---|---|---|---|
| 1 | `T-001/T-001-draft-contract.md` | `27d32a7dbe76640d45ecb56039a662ca4aca4fa170789cc2aac5f2b20cab4a5d` | `27d32a7dbe76640d45ecb56039a662ca4aca4fa170789cc2aac5f2b20cab4a5d` | MATCH |
| 2 | `T-001/T-001-tier2-spec.md` | `9d6925cda27190ec657620618eb696318f2f043960b0654ef77837b3464fd18c` | `9d6925cda27190ec657620618eb696318f2f043960b0654ef77837b3464fd18c` | MATCH |
| 3 | `T-001/T-001-verification.md` | `dcba019e226a0c8138dcfe18d0db77b3be4e152622fe0ed9bf94b56c2ff9846f` | `dcba019e226a0c8138dcfe18d0db77b3be4e152622fe0ed9bf94b56c2ff9846f` | MATCH |
| 4 | `T-002/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | MATCH |
| 5 | `T-002/T-002-draft-contract.md` | `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` | `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` | MATCH |
| 6 | `T-002/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | MATCH |
| 7 | `T-002/T-002-tier2-spec.md` | `e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28` | `e7ee71e5cc0b554c614fd731d9a9d25daab609aaaef9d5e53163ac4ca58bbe28` | MATCH |
| 8 | `T-002/T-002-verification.md` | `69c488d64467958539c3c9b0f32848c35682c8ff948abd3f2054d708073b3d56` | `69c488d64467958539c3c9b0f32848c35682c8ff948abd3f2054d708073b3d56` | MATCH |
| 9 | `T-002/t002-fixtures/f01-missing-column.csv` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | MATCH |
| 10 | `T-002/t002-fixtures/f02-empty-field.csv` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | MATCH |
| 11 | `T-002/t002-fixtures/f03-malformed-email.csv` | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` | `420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11` | MATCH |
| 12 | `T-002/t002-fixtures/f04-duplicate-row.csv` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | MATCH |
| 13 | `T-002/t002-fixtures/f05-wrong-column-count.csv` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | MATCH |
| 14 | `T-002/t002-fixtures/f06-valid.csv` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | MATCH |
| 15 | `T-002/t002-fixtures/f07-empty-name.csv` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | MATCH |
| 16 | `T-002/t002-fixtures/f08-duplicate-case.csv` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | MATCH |
| 17 | `T-002/t002-fixtures/f09-extra-column.csv` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | MATCH |
| 18 | `T-002/t002-fixtures/f10-whitespace-email.csv` | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` | `7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa` | MATCH |
| 19 | `T-002/t002-fixtures/f11-header-only.csv` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | MATCH |
| 20 | `T-003/T-003-draft-contract.md` | `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` | `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` | MATCH |
| 21 | `T-003/T-003-tier2-spec.md` | `0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92` | `0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92` | MATCH |
| 22 | `T-003/T-003-verification.md` | `e2fabcce87a2d8ad680052884f35692e4317bd2f9e504db182b465f6e8fdcd89` | `e2fabcce87a2d8ad680052884f35692e4317bd2f9e504db182b465f6e8fdcd89` | MATCH |
| 23 | `T-004/T-004-draft-contract.md` | `6ebfa48887dc5a64d9a2c2f19bd5d77be0b9cc79e8a26afeb7b4bb0000c7ac9b` | `6ebfa48887dc5a64d9a2c2f19bd5d77be0b9cc79e8a26afeb7b4bb0000c7ac9b` | MATCH |
| 24 | `T-004/T-004-tier2-spec.md` | `8b75bbc6937730b5761fbd244c2050836e78af7078e4f76b156b942c337b9e21` | `8b75bbc6937730b5761fbd244c2050836e78af7078e4f76b156b942c337b9e21` | MATCH |
| 25 | `T-004/T-004-verification.md` | `d4a93d642e03636d417d00024d201d45c948508a3ec3dbd83e076a0c48d08541` | `d4a93d642e03636d417d00024d201d45c948508a3ec3dbd83e076a0c48d08541` | MATCH |
| 26 | `T-005/T-005-draft-contract.md` | `998365163cd7cdff6a7cba0166d36bc5174a5fbd842fe74f46980caf22fa9f77` | `998365163cd7cdff6a7cba0166d36bc5174a5fbd842fe74f46980caf22fa9f77` | MATCH |
| 27 | `T-005/T-005-tier2-spec.md` | `ebfb1a686c5469c1aeb44f4f39179750a64873e262a900609bcf021d8c18ac2b` | `ebfb1a686c5469c1aeb44f4f39179750a64873e262a900609bcf021d8c18ac2b` | MATCH |
| 28 | `T-005/T-005-verification.md` | `7df63193153a9740dce644f206eca423944d46102d7490454ef24bd216a8c7c9` | `7df63193153a9740dce644f206eca423944d46102d7490454ef24bd216a8c7c9` | MATCH |
| 29 | `T-006/T-006-draft-contract.md` | `228bfedffc42bd4cc5a087e2bb8d5f0f32dac8dec8ac5dba3bdd344a6863f6f9` | `228bfedffc42bd4cc5a087e2bb8d5f0f32dac8dec8ac5dba3bdd344a6863f6f9` | MATCH |
| 30 | `T-006/T-006-tier2-spec.md` | `f710d05e019adc9d578934a5d73d4e786ad971e2bb92e0bb70a037fbb234d690` | `f710d05e019adc9d578934a5d73d4e786ad971e2bb92e0bb70a037fbb234d690` | MATCH |
| 31 | `T-006/T-006-verification.md` | `99ec03e58c38e523cab83338faf8b3a653517f86a5e8cfe6047e8b1b26ed787b` | `99ec03e58c38e523cab83338faf8b3a653517f86a5e8cfe6047e8b1b26ed787b` | MATCH |
| 32 | `gate1-cover-note.md` | `732347595849e5378cd2fbaa59b0de52ba9a530167b2cc24aab0d6202ab4ce7e` | `732347595849e5378cd2fbaa59b0de52ba9a530167b2cc24aab0d6202ab4ce7e` | MATCH |

Post-audit result: 32/32 MATCH against frozen hashes. Batch unmodified by this audit: CONFIRMED.
