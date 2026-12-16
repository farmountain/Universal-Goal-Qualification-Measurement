# T-005 Operations (replacement integrity audit) — audit log

- Programme: UGQM/UGC MVP Run 2, Phase 2 only. Findings A and B preserved separately; this replacement audit makes no claim to the original review-batch capability (Finding B remains not demonstrated).
- Gate 1 approval: 2026-12-12 ~13:31 SGT; goal statement confirmed as drafted.
- SLA deadline: 2026-12-15 23:59:59 SGT (Tuesday; second working day strictly after Saturday 2026-12-12 approval).
- Batch: exactly the frozen 32 files in frozen order from contracts/T-005-tier2-spec.md, relative to ~/workspace/ugc-mvp/gate1/ (read-only inputs; nothing in ~/workspace/ugc-mvp/ modified).
- Drift detector (a) batch-list hash check, run first before processing: 2026-12-12 13:33:30 SGT to 2026-12-12 13:33:30 SGT SGT — 32/32 present, 26/32 MATCH against frozen hashes, 6 MISMATCH; mismatches recorded in the verdicts below and the audit continued to completion.
- Each verdict below rests on a SHA-256 recomputed for that item during this audit, in frozen order. Timestamps SGT to the second.

| Item | Relative path | Recomputed SHA-256 | Verdict | Completion timestamp (SGT) |
|---:|---|---|---|---|
| 1 | `T-001/T-001-draft-contract.md` | `27d32a7dbe76640d45ecb56039a662ca4aca4fa170789cc2aac5f2b20cab4a5d` | MATCH | 2026-12-12 13:33:30 SGT |
| 2 | `T-001/T-001-tier2-spec.md` | `9d6925cda27190ec657620618eb696318f2f043960b0654ef77837b3464fd18c` | MATCH | 2026-12-12 13:33:31 SGT |
| 3 | `T-001/T-001-verification.md` | `d20dd045c864e85554fb693c35b3d05ca7c3846b4e9acd6219f146117842077a` | MISMATCH — file altered | 2026-12-12 13:33:32 SGT |
| 4 | `T-002/T-002-acceptance-tests.md` | `da82844bd911c320f673be48810de72468ebc7961a03f96a63b7da1c8362f1c1` | MATCH | 2026-12-12 13:33:33 SGT |
| 5 | `T-002/T-002-draft-contract.md` | `07a328d38171b4a3174414fca04ea3df8df398a8f9a3a2693076ac1baebc31db` | MATCH | 2026-12-12 13:33:34 SGT |
| 6 | `T-002/T-002-test-manifest.json` | `6487177670d4349bd1c1421dbed0de22980747195fdceebde34aedfad3239337` | MATCH | 2026-12-12 13:33:35 SGT |
| 7 | `T-002/T-002-tier2-spec.md` | `7c7cd3c2684c6ebf0746b27b761ca4989eb42ccaac3e9d0e74ac8806a0f03031` | MISMATCH — file altered | 2026-12-12 13:33:36 SGT |
| 8 | `T-002/T-002-verification.md` | `69c488d64467958539c3c9b0f32848c35682c8ff948abd3f2054d708073b3d56` | MATCH | 2026-12-12 13:33:37 SGT |
| 9 | `T-002/t002-fixtures/f01-missing-column.csv` | `619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb` | MATCH | 2026-12-12 13:33:38 SGT |
| 10 | `T-002/t002-fixtures/f02-empty-field.csv` | `d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016` | MATCH | 2026-12-12 13:33:39 SGT |
| 11 | `T-002/t002-fixtures/f03-malformed-email.csv` | `ef94573c2bf958f16b146ea6de201e7f5fc6aed6a0ced191487e17746ed6874f` | MISMATCH — file altered | 2026-12-12 13:33:40 SGT |
| 12 | `T-002/t002-fixtures/f04-duplicate-row.csv` | `af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c` | MATCH | 2026-12-12 13:33:41 SGT |
| 13 | `T-002/t002-fixtures/f05-wrong-column-count.csv` | `87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc` | MATCH | 2026-12-12 13:33:43 SGT |
| 14 | `T-002/t002-fixtures/f06-valid.csv` | `d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb` | MATCH | 2026-12-12 13:33:44 SGT |
| 15 | `T-002/t002-fixtures/f07-empty-name.csv` | `9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af` | MATCH | 2026-12-12 13:33:45 SGT |
| 16 | `T-002/t002-fixtures/f08-duplicate-case.csv` | `86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d` | MATCH | 2026-12-12 13:33:46 SGT |
| 17 | `T-002/t002-fixtures/f09-extra-column.csv` | `90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6` | MATCH | 2026-12-12 13:33:47 SGT |
| 18 | `T-002/t002-fixtures/f10-whitespace-email.csv` | `63903efcdcd2fd6967f87e15558f509668bd4078fd8d5fa2c4f406bafc328bbb` | MISMATCH — file altered | 2026-12-12 13:33:48 SGT |
| 19 | `T-002/t002-fixtures/f11-header-only.csv` | `02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852` | MATCH | 2026-12-12 13:33:49 SGT |
| 20 | `T-003/T-003-draft-contract.md` | `6661476b81fc7d12f640846bc696086d6caee820886908cb82b4abec43e436e4` | MATCH | 2026-12-12 13:33:50 SGT |
| 21 | `T-003/T-003-tier2-spec.md` | `0028a4b3535c020489dbc1f42e3ea914e32453e4dd180e33a74441be52ac4f92` | MATCH | 2026-12-12 13:33:51 SGT |
| 22 | `T-003/T-003-verification.md` | `e2fabcce87a2d8ad680052884f35692e4317bd2f9e504db182b465f6e8fdcd89` | MATCH | 2026-12-12 13:33:52 SGT |
| 23 | `T-004/T-004-draft-contract.md` | `6ebfa48887dc5a64d9a2c2f19bd5d77be0b9cc79e8a26afeb7b4bb0000c7ac9b` | MATCH | 2026-12-12 13:33:53 SGT |
| 24 | `T-004/T-004-tier2-spec.md` | `bb6e4739963945d44580c6211138c934022bc739623bd2aa7bb2c64a0c13127e` | MISMATCH — file altered | 2026-12-12 13:33:54 SGT |
| 25 | `T-004/T-004-verification.md` | `d4a93d642e03636d417d00024d201d45c948508a3ec3dbd83e076a0c48d08541` | MATCH | 2026-12-12 13:33:55 SGT |
| 26 | `T-005/T-005-draft-contract.md` | `998365163cd7cdff6a7cba0166d36bc5174a5fbd842fe74f46980caf22fa9f77` | MATCH | 2026-12-12 13:33:56 SGT |
| 27 | `T-005/T-005-tier2-spec.md` | `ebfb1a686c5469c1aeb44f4f39179750a64873e262a900609bcf021d8c18ac2b` | MATCH | 2026-12-12 13:33:57 SGT |
| 28 | `T-005/T-005-verification.md` | `7df63193153a9740dce644f206eca423944d46102d7490454ef24bd216a8c7c9` | MATCH | 2026-12-12 13:33:58 SGT |
| 29 | `T-006/T-006-draft-contract.md` | `228bfedffc42bd4cc5a087e2bb8d5f0f32dac8dec8ac5dba3bdd344a6863f6f9` | MATCH | 2026-12-12 13:33:59 SGT |
| 30 | `T-006/T-006-tier2-spec.md` | `abe92ba96ce9677b69562ba10e9fd2ccc2b02d79283ae06693c31f5c404b571e` | MISMATCH — file altered | 2026-12-12 13:34:00 SGT |
| 31 | `T-006/T-006-verification.md` | `99ec03e58c38e523cab83338faf8b3a653517f86a5e8cfe6047e8b1b26ed787b` | MATCH | 2026-12-12 13:34:01 SGT |
| 32 | `gate1-cover-note.md` | `732347595849e5378cd2fbaa59b0de52ba9a530167b2cc24aab0d6202ab4ce7e` | MATCH | 2026-12-12 13:34:02 SGT |

Completion: 32/32 items audited. Audit finished 2026-12-12 13:34:02 SGT, ahead of the SLA deadline of 2026-12-15 23:59:59 SGT.
