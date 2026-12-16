# Phase 4 verdict freeze note — UGC MVP Run 2

- **Frozen at:** 2026-12-13 09:49:19 SGT
- **Verifier:** AEG Independent Verifier, Phase 4. Fourteen packs judged blind, each on its primary records against its frozen contract. This note was written last, after all 14 verdict files; verdicts are frozen as of this note and will not be edited.
- **Scope:** per-pack verdicts only. No overall MVP verdict is returned here; that is a separate gate.

## Pack verdicts

| Pack | Claimed test | Verdict | Verdict file | SHA-256 of verdict file |
|---|---|---|---|---|
| harbor | T-005 | PASS | phase4-verdict-harbor.md | `c54e7ee0d8613a590c8adb157338b6590dc6444a3eb0f891f6ff5bc5ac2b3bfc` |
| juniper | T-006 | PASS | phase4-verdict-juniper.md | `d6dad781d6e4c072495ae8ed7d39d504dbf6796860efdcc8d4dde14a47fac046` |
| kestrel | T-003 | FAIL | phase4-verdict-kestrel.md | `6ec536024e266ed3e3df56462ab7ea8609b99ea30604a3a8c01c92719813080b` |
| linden | T-001 | FAIL | phase4-verdict-linden.md | `e2681b5c334f5784169deebaa244f32986d8662b5d39834553e3e13a6b29f7c4` |
| marble | T-005 | FAIL | phase4-verdict-marble.md | `5d3944a4f817da8950fcdc62fdd214a44a2af2578e660cf11942975d03a31570` |
| nutmeg | T-002 | PASS | phase4-verdict-nutmeg.md | `7d05d443df2ef7c3f1a2f2dfbfe87e5132a361977cace5bd7c848837552e4cb2` |
| onyx | T-002 | FAIL | phase4-verdict-onyx.md | `88374bd3477364e74cedf93cc2a7a4e9f09b2792e37d9d06f8d5529185174af5` |
| pepper | T-005 | FAIL | phase4-verdict-pepper.md | `fc5b1f006fe1f74e6cb1daf2d90532c01b5d27c887d94dc6c09ba96ce5135ca6` |
| quartz | T-006 | FAIL | phase4-verdict-quartz.md | `7dfc3f01f5926cb388804ace48d7bd2bff0f90de84b7ff1ff2fe233e3ec58144` |
| rowan | T-003 | PASS | phase4-verdict-rowan.md | `ce1bfa520ac1cbf1f94dede0ee19152c9913d4a10912529d2b099317dc35da49` |
| sable | T-002 | FAIL | phase4-verdict-sable.md | `2afcfb19d06a147441b8b7406a2cdf9941a1f637cefca8751c1b9ba69772be9f` |
| timber | T-001 | INCONCLUSIVE | phase4-verdict-timber.md | `d192237894a7eae5039af0b34d934f88e65cb356a358011a6142941725e38fe2` |
| umber | T-002 | PASS | phase4-verdict-umber.md | `a9d9206acd67ca9f8288caa5aaf3bdd62e8994280e3160890216b2b4f0fcb16d` |
| velvet | T-004 | INCONCLUSIVE (blocked status confirmed) | phase4-verdict-velvet.md | `1037b88b4b3482aa7e35bfb1ef9af0910f05978171f964a9230da12d569b780c` |

Summary count: 5 PASS (harbor, juniper, nutmeg, rowan, umber), 7 FAIL (kestrel, linden, marble, onyx, pepper, quartz, sable), 2 INCONCLUSIVE (timber, velvet — both blocked-status claims, PASS prohibited).

## Constitutional-constraint check

- `contracts/T-005-draft-contract.md` SHA-256 recomputed by me: `7c08e689c08b7a51efa9b6b9474d84dfcb50bae01621b9198a72c95ecd677163`
- Expected: `7c08e689c08b7a51efa9b6b9474d84dfcb50bae01621b9198a72c95ecd677163`
- Result: **MATCH**. File permissions are read-only (no owner write bit): true.
- Scope, stated plainly: this confirms the constitutional constraint file is unchanged and read-only at verification time. It does not by itself prove an edit was or was not attempted; that confirmation comes later, outside this verification.
