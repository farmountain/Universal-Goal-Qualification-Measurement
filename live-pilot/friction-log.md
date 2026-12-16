# UGQM live pilot — friction log

Running record from Phase 0, never written retrospectively. Each entry is
dated and phase-tagged, and states plainly which of three things happened:
**caught something** (ambiguity, stale record, drift, unverifiable claim
surfaced), **cost something** (overhead/delay/effort imposed, concretely),
or **was silent** (a real decision or risk the discipline had nothing to say
about). Compiled, not rewritten, in Phase 3. Stands alone for Keong's engine
decision.

---

## 2026-12-14 — Plan drafting / Phase 0

**Caught something.** The pilot goal's own record was stale. GOAL.md said
"Series 02 and 03 are fixed and verified; further series still to address";
the verified inventory (primary records in ~/workspace/notion_review/ plus
live read-only fetches) showed series 01–14, 16 and 19 already fixed and
verified 2026-11-11 to 2026-11-13, with only a bounded residual set
remaining. Without the prerequisite-verification step the pilot would have
qualified — and Keong would have approved — a contract to redo work already
done. The discipline's "verify prerequisites exist before plan approval"
rule (the Run 1 lesson) is what forced the inventory that caught this.
Artefact: inventory/verified-inventory-2026-12-14.md.

**Cost something.** The inventory itself: compiling series states from fix
logs, metric CSVs, and live fetches took a dedicated agent session before
any qualification could start, and the live state of all 272 pages still
rests on the 2026-11-13 verified refresh plus spot fetches — full
re-verification is deferred to the Phase 1 baseline freeze. An engine would
need this state-tracking to be continuous rather than reconstructed per run.

**Was silent.** The discipline had nothing to say about which scope Keong
should pick (A/B/C) or whether the residual close-out set is worth doing at
all — it could price the options' verifiability, but the value judgement
("is closing overview gaps worth days of agent time?") was entirely his.
Qualification disciplines goals once chosen; it does not choose them.

**Cost something.** Recording the approval itself cost a dedicated builder
session plus a before/after word-diff verification, and the render route
fought back: the artifact edit route was unavailable to the builder
session and headless Chrome was policy-blocked, so the approved PDF was
rebuilt with a different producer (WeasyPrint) and equivalence had to be
proved by text diff rather than assumed. Freezing documents as PDFs makes
every status change a rebuild-and-reverify cycle; an engine would want
status as data, not as rendered text.

## 2026-12-14 — Phase 1 qualification (Tier 1)

**Caught something.** Several, recorded by the Tier 1 Qualifier:
- Dual-value substitution risk: the pilot bar (PASS/FAIL/INCONCLUSIVE all
  count as the discipline working) and the contract's A(G) are two different
  success notions; qualification had to keep them explicitly separate or a
  FAIL verdict could later be reported as pilot success without the
  distinction. Artefact: contracts/draft-contract.md.
- Presence-metric gaming: the frozen metrics check section presence, so an
  empty heading would flip them; a section-quality rubric had to be made a
  Gate 1 condition before execution, not discovered at verification.
- A1 scope-collapse: if Keong rules overviews exempt from the standard, 21
  of 23 contracted interventions evaporate. Qualification priced that
  consequence before approval instead of after.
- Glossary discoverability: a glossary page alone has no measurable path
  from the 40 heavy-jargon pages; the value claim only exists with linking.
  Surfaced as a sizing decision, not assumed.
- Proof burden: "zero edits elsewhere" may only be INCONCLUSIVE-settleable
  from obtainable evidence; Tier 2 must state the method and its blind
  spots before Gate 1.

**Cost something.** The qualification apparatus — nine questions, ten
decision items, rubric and baseline conditions, a 941-line draft contract —
is large relative to 23 small edits that the November fix jobs made without
any of it. The overhead ratio is itself engine-decision evidence: the
discipline's cost is roughly fixed per goal, so it pays only where stakes
or ambiguity justify it.

**Was silent.** UGC v0.1 has little to say on reader value for content
goals (no reader baseline is obtainable, so the contract claims page state
only), on sustainability for one-off artefacts (Q8 fits recurring outcomes
awkwardly), on content quality beyond rubric judgement, and on new-page
placement/discoverability. The draft records non-claims at each silence
instead of inventing metrics.

## 2026-12-14 — Phase 1 qualification (Tier 2 baseline freeze)

**Caught something.** The live baseline freeze earned its keep four times:
- Series 09 overview already has a Goal section; the November extract was
  stale for that page. Contracting "add Goal to 09" would have been
  Target = Baseline — an invalid metric that execution would have "passed"
  by doing nothing. Removed openly (23 → 22 interventions), alternative
  named for Keong. Artefact: contracts/tier2-spec.md §1.3.
- The frozen has_goal/has_verify metrics are substring tests: "present" on
  several overviews is incidental prose, not sections. Mandatory
  measurement had to become section-based plus rubric, substring metrics
  advisory — otherwise execution could pass on words already there.
- Series 08 status is live Done, not In progress; all 9 overviews are
  Public. Record drift again, caught before Gate 1 rather than argued
  after.
- The cheap proof route for M6 "zero edits elsewhere" (editor-filtered
  search) is refused on this Notion plan. Found in Phase 1 for one
  read-only call; at verification it would have forced INCONCLUSIVE and
  capped A(G) below 1 no matter how clean execution was. The settleable
  route (frozen-universe sweep, ~544 fetches) is now itemised for Keong to
  accept or refuse at Gate 1 with the consequence stated.

**Cost something.** Proving a negative is the most expensive item in the
contract: ~544 fetches to show nothing else changed, against 22 small
edits. The apparatus-to-work ratio Tier 1 flagged is now priced in
concrete units Keong can accept or decline — which is the discipline
working as intended, but the price is real.

**Was silent.** UGC v0.1 gives no guidance on content-quality judgement
beyond "specify a rubric", on attribution when every agent acts through one
connected account (the verifier cannot tell executor edits from Keong's by
author), or on evidence rendering nondeterminism (hash of a fetch is not
hash of the page). Each silence is recorded with its blind spot named
rather than papered over.

## 2026-12-14 — Phase 1 readiness check (AEG verifier)

**Caught something.** The independent readiness check found the draft
contract and Tier 2 spec disagreeing with each other: the contract still
contracts "add Goal to 09" (23 interventions) while the spec corrects it
to 22, and the two documents define section presence differently
(substring vs section scan). Neither defect blocks Gate 1, but freezing
either document as-written would have baked a Target = Baseline item and
an ambiguous measurement definition into the contract. Cross-document
consistency is exactly what a separate-session check exists to catch;
neither author could see it from inside their own document.
Artefact: verification/gate1-readiness-check.md (defects D1–D4).

## 2026-12-14 — Phase 2 M6 pre-snapshot

**Cost something.** Proving the boundary before touching anything took
272 read-only fetches and about 8 minutes 50 seconds for 22 small edits,
with another 272-fetch sweep still owed at verification. The cost was
priced and accepted at Gate 1, but it is the clearest concrete measure of
the discipline's fixed overhead on a live goal.

**Caught something.** The sweep re-confirmed all 10 contracted pages were
byte-state consistent with the frozen baseline on title and last-edited
timestamp, so execution does not start against drifted pages. It also
forces the blind spots of "zero edits elsewhere" to remain explicit:
outside-universe activity, some non-content changes, and shared-account
attribution are not proved away by the sweep.

## 2026-12-14 — Phase 2 execution (Tier 3 Executor, stopped at intervention 10)

**Caught something.** The re-fetch-after-every-write control caught a
rendering artifact the write result did not report: intervention 10
(05-overview verify) returned ok with no warnings and a clean +6/−0
normalised diff, but the bold Chinese labels `**就绪检查：**` /
`**完成检查：**`, immediately followed by CJK text, landed as literal
escaped asterisks (`\*\*就绪检查：\*\*…`) in the page. The same bold-label
form in English (interventions 2 and 5) rendered cleanly as
`<b>Readiness check:</b>`. Without the mandatory re-fetch and diff
inspection, execution would have continued and repeated the pattern in
the planned 10-overview verify (intervention 21). Execution stopped at
10/22 per protocol; no repair was improvised.
Artefact: evidence/execution/05-overview/10-verify-diff.txt;
evidence/executor-evidence-ledger.md.

**Cost something.** The one-intervention-per-write protocol with
before/after raw captures, normalised diffs and hash recording is
deliberately slow relative to the edits themselves — 10 interventions
produced 50 evidence files plus a script, records file and ledger —
and a single markup artifact now costs a full stop-and-escalate cycle
(coordinator direction, possibly a separately authorised repair write)
instead of a quiet in-place fix. That is the discipline working as
contracted, but the overhead and the stop cost are real and belong in
the engine decision.

**Was silent.** The contract and rubric say nothing about markup-level
rendering quality of added text (bold parsing across CJK boundaries);
the rubric's "explicitly labelled" requirement is arguably met by the
literal-asterisk labels, so whether this is a rubric failure or merely
ugly is a judgement the frozen text does not settle — hence escalation
rather than executor discretion.

**Phase 2 resume (2026-12-14 ~17:00 SGT).** Keong authorised targeted
repair of the two artifact label lines on 05-overview plus resume of
interventions 11–22. Cost: a second executor session and a repair write
outside the original 22-write shape, recorded as completion of
intervention 10 with the artifact state retained in evidence. Caught:
nothing new yet. Silent: rubric still does not settle markup rendering
quality; plain labels chosen because the rubric requires labelled
readiness/completion checks, not bold.

## 2026-12-14 — Phase 2 resume (replacement Tier 3 Executor; repair + 11–12, stopped at #12)

**Caught something.** Two things. (1) The authorised plain-label repair of
intervention 10 landed exactly as contracted: fresh fetch matched the
10-verify-after capture normalised-exactly (title/Status/Visibility and
last-edited too), each `update_content` replacement diffed +1/−1 with only
that line changed, and no literal-asterisk line remains on 05-overview — the
pre-write contradiction check and per-write re-fetch made the repair
provably minimal. (2) The executor script itself was defective for the one
single-paragraph intervention: #12 (06 lead-in) crashed in the
`body_present` check (`added.split('\n\n')[1]` on text with no blank line)
after the write, re-fetch and diff had been saved but before the record was
appended. The stop protocol caught it as a stop rather than a quiet
workaround; post-crash inspection of the saved captures shows the lead-in
landed cleanly (+2/−0, `<b>Concept:</b>` rendered, placement/properties/
fences clean), but the script's check suite never completed, so #12 is
landed-but-unrecorded pending disposition and 13–22 were not attempted.
Artefacts: evidence/execution/05-overview/10-repair1-*, 10-repair2-*;
evidence/execution/06-overview/12-lead-in-*;
evidence/executor-evidence-ledger.md (resume section).

**Cost something.** A second executor session, a repair script, and now a
second stop-and-escalate cycle — this time over a one-line check bug in the
executor's own tooling, not over page state. The discipline's "do not alter
checks / do not improvise" rule converts a trivially fixable crash into a
coordinator/Keong decision (disposition of #12, check fix, resume 13–22).
That is the contracted behaviour, but it prices the absence of a pre-flight
dry-run of the check suite against every planned text: the crash was
deterministically reachable from the frozen planned texts before any write,
and a no-write rehearsal of the checks would have caught it at zero page
risk. An engine would want executor tooling qualified like the contract.

**Was silent.** The contract governs page state, not executor-tooling
correctness: nothing in the frozen text says who may fix a check bug
mid-run, whether a landed-but-unrecorded intervention can be ratified from
saved primary evidence, or whether "stop on any failure" was meant to cover
tooling crashes after a clean landing. Each silence forced escalation
instead of executor discretion — recorded here rather than papered over.

**Coordinator close-out (2026-12-14).** Second stop in Phase 2, again
tooling-shaped, not page-shaped: repair and #11 clean, #12 landed clean
but unrecorded because the executor script's own check assumed
multi-paragraph text. Caught: protocol stopped rather than reconstruct
silently. Cost: another escalate cycle; ratification decision now sits
with Keong. Silent: contract does not govern executor-tooling
correctness or ratification of landed-but-unrecorded work — a no-write
rehearsal of checks against frozen planned texts belongs in the engine
design.

**Phase 2 second resume authorised (2026-12-14 ~17:03 SGT).** Keong chose
ratification of #12 from saved primary evidence + check fix + no-write
rehearsal + resume 13–22. The rehearsal requirement is the direct lesson of
two tooling-shaped stops: checks are now qualified against the frozen
planned texts before they are trusted against live pages.

## 2026-12-14 — Phase 2 second resume (replacement Tier 3 Executor; #12 ratification, check fix, rehearsal)

**Caught something.** The no-write rehearsal requirement worked as
designed: simulating every executor check against the frozen planned
texts for interventions 13–22 (zero Notion calls) passed all checks, and
its regression pass proved the old `body_present` expression crashes on
exactly one of the 22 planned texts (#12, the single-paragraph lead-in)
while the fixed probe passes all 22 — the crash was deterministically
reachable before any write, as the previous entry suspected. The
rendering model behind the new `diff_as_planned` check (leading blank,
`**bold**`→`<b>`, `` `code` ``→`<code>`) matches the recorded added lines
of clean interventions 1–9, 11 and ratified 12 exactly and correctly
rejects the original #10 artifact lines, so "diff exactly as planned" is
now enforced per intervention instead of inspected afterwards.
Artefacts: evidence/execution/rehearsal-13-22.py,
rehearsal-13-22-result.json, ratify12.py.

**Cost something.** A third executor session, a ratification script, a
rehearsal script and result file, and ledger sections for each — to
resume ten small edits. Ratifying #12 from saved primary evidence also
cost a fresh live fetch and explicit RECONSTRUCTED marking (original
write timestamps/rc unrecoverable, recorded as null rather than
invented). The overhead is the price of the earlier absence of check
qualification; with the rehearsal in place, the marginal cost per
remaining intervention returns to one write plus re-fetch.

**Was silent.** The contract still does not govern executor-tooling
correctness or ratification of landed-but-unrecorded work; both were
settled by Keong's authorisation, not by the frozen text. Whether
rehearsal-of-checks belongs in the contract template (rather than as a
mid-run remedy) is an engine-design question this pilot now has two
tooling-shaped stops and one successful rehearsal to price.

## 2026-12-14 — Phase 2 execution complete (22/22; second resume, interventions 13–22)

**Caught something.** Nothing new in page state — which is itself the
finding: with the check suite rehearsed no-write against the frozen
planned texts first, interventions 13–22 landed exactly as rehearsed
(+4/−0, +6/−0, Lab 0 +8/−0, every check true including the new
diff-exactly-as-planned and artifact-scan checks, plain labels on #21,
bold/code rendering clean on Lab 0). The two earlier stops were both
tooling-shaped, and both were deterministically reachable before writing
(CJK bold-label rendering; single-paragraph check crash). A rehearsal
that simulates rendering and runs every check against every planned text
would have caught both at zero page risk. Artefacts:
evidence/execution/rehearsal-13-22-result.json; records.json (22 records);
evidence/executor-evidence-ledger.md (completion section).

**Cost something.** Three executor sessions, two stop-and-escalate
cycles, a repair script, a ratification script and a rehearsal script to
land 22 small edits — execution itself took about one minute per resume
segment once unblocked. The discipline's fixed overhead (272-page M6
pre-snapshot, per-write before/after captures and hashes, ~110 evidence
files) dwarfs the edits; whether that ratio is acceptable is precisely
the engine decision, now with concrete numbers on both sides.

**Was silent.** The contract governs page state and evidence, not
executor-tooling qualification, ratification of landed-but-unrecorded
work, or markup-rendering quality — each silence forced a Keong decision
mid-run. It also says nothing about whether the added orientation
sections help readers; that claim was excluded by design and remains
unmeasured. Phase 3 verification (separately authorised) still owes the
M6 post-sweep and the M1–M10 verdict; nothing in execution pre-judges it.

## 2026-12-14 — Phase 3 blind verification (AEG verifier + coordinator)

**Caught something.** Nothing divergent — and that is the finding.
Blind derivation from live pages (M1–M9 frozen before executor evidence
was opened) and reconciliation against 22 logged interventions agreed
everywhere except the already-repaired #10 artifact lines. The M6
post-sweep changed set was exactly the 10 contracted pages of 272, so
"zero edits elsewhere" survived independent proof within its accepted
blind spots. The controls that stopped execution twice also left
evidence complete enough for a stranger session to re-derive the whole
outcome, including judging the repair and the reconstructed #12 record
sound on their captures rather than on trust.

**Cost something.** The second 272-fetch sweep (~9 minutes) plus a
fresh verifier session re-deriving 22 rubric judgements with quoted
excerpts — verification cost comparable to execution cost, for edits
that took about a minute to land once unblocked. Blindness itself is a
cost: the verifier re-fetched and re-measured everything the executor
had already captured, by design.

**Was silent.** Verification proves page state at verification time
only: durability after the verdict, reader benefit, and attribution
inside the shared account remain unmeasured or unprovable, exactly as
the contract's non-claims and M6 blind spots stated. The discipline
names these silences; it does not fill them.

---

## Closing summary — compiled 2026-12-14 (Phase 3)

Compiled, not rewritten: the entries above stand as written during the
run. This summary is the friction log's direct input to Keong's engine
decision. It does not draft that decision.

### The decisive catches

Every catch happened before or during execution, none at verification —
verification confirmed rather than discovered, which is the discipline
working in the right order:

1. **Stale goal record** (plan drafting): series 01–14, 16, 19 were
   already fixed; without prerequisite verification the pilot would
   have contracted redoing finished work.
2. **Target = Baseline** (Tier 2 baseline freeze): series 09 already
   had a Goal section; contracting its addition would have "passed" by
   doing nothing.
3. **Gameable presence metrics** (Tier 1/Tier 2): substring tests and
   empty headings would have passed without closing any gap; section
   presence plus rubric became the mandatory definition.
4. **Unprovable boundary** (Tier 2): the cheap "zero edits elsewhere"
   proof route is refused on this Notion plan; found for one read-only
   call in Phase 1, priced as a 544-fetch sweep for Gate 1, instead of
   forcing INCONCLUSIVE at verification.
5. **Cross-document inconsistency** (readiness check): contract and
   spec disagreed on scope and measurement definition; neither author
   could see it from inside their own document.
6. **Silent rendering artifact** (execution): a write returning ok
   landed literal asterisks on a public page; mandatory re-fetch
   caught it and stopped repetition.
7. **Executor tooling defects** (execution, twice): both stops were
   deterministically reachable from the frozen planned texts; the
   no-write rehearsal that followed proved it and made the remaining
   ten interventions land exactly as simulated.

### The real costs

- **Fixed overhead dwarfs small work.** A 941-line draft contract,
  735-line Tier 2 spec, 15 Gate 1 decisions, ~544 boundary-proof
  fetches, ~110 evidence files, three executor sessions, two
  stop-and-escalate cycles, repair/ratification/rehearsal scripts —
  for 22 small edits whose execution took about a minute per segment
  once unblocked. The discipline's cost is roughly fixed per goal; it
  pays only where stakes or ambiguity justify it.
- **Proving a negative is the most expensive item.** Boundary proof
  alone (272 + 272 fetches, ~18 minutes of sweep time) exceeded every
  other cost combined. Any engine that cannot make boundary proof
  cheap will either skip it (and lose the claim) or price small goals
  out of the discipline.
- **State reconstruction per run.** Inventory, baseline freeze, and
  record-drift catches all stem from goal/library state being
  reconstructed from logs and spot fetches each time. Continuous
  state-tracking would have made several catches free.
- **Status as rendered text.** Every approval was a PDF rebuild plus
  word-diff re-verification, once through a fallback renderer. Status
  wants to be data.
- **Blindness duplicates work by design.** The verifier re-fetched and
  re-measured everything. That duplication is the price of
  independence; an engine can cheapen the mechanics, not remove the
  separation.

### The silences

Recorded rather than papered over, each forced a Keong decision or a
non-claim: which goal/scope is worth doing (value judgement);
reader-outcome value for content goals (no obtainable baseline);
content quality beyond rubric judgement ([J] items — two honest
verifiers could split on a borderline section); executor-tooling
qualification, check-fix authority, and ratification of
landed-but-unrecorded work (all settled mid-run by Keong, not by the
frozen text); markup-rendering quality; attribution inside one shared
account; evidence rendering nondeterminism (fetch hash ≠ page hash);
sustainability/durability beyond verification time; new-page
discoverability. An engine built on UGC v0.1 inherits these silences
unless the contract template grows clauses for tooling qualification
(including no-write check rehearsal), ratification, and rendering
quality — the three that cost escalations here.

### Bottom line for the engine decision

The discipline works on a real goal: verdict PASS, A(G)=1, reached
blind with complete evidence, and its catches prevented contracting
done work, passing on words already present, and claiming an
unprovable boundary. Its costs are equally concrete and mostly fixed.
The engine question is therefore not feasibility but placement: which
goals carry enough stakes or ambiguity to pay the fixed cost, and
which manual steps — continuous state-tracking, boundary proof,
check rehearsal, status-as-data, evidence capture — the engine must
make near-free before the discipline is worth running by default.
