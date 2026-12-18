"""Placement rules as structured contract data + generated rehearsal
traps (fix phase, Fix 1).

Proof run 1 root cause: rehearsal planted-bad cases were hand-supplied
per check, so a shape nobody listed — target word "Goal" inside a
subsection title ("### 3.2 Goal Condition Accuracy") — was never
rehearsed, and the executor's substring heading matcher placed the
glossary link wrongly on 1 of 40 pages (G2 fail 39/40).

Fix: a placement rule is structured contract data (anchor heading text,
heading level, match mode, uniqueness, fallback). Bare substring
matching is lint-rejected at qualification. The harness GENERATES
planted-bad cases from the rule by mutation; a rule that cannot
generate its trap set (underspecified) fails qualification validation.
The executor's placement function must produce an acceptable claim on
planned-good bodies and on every generated trap body (on a trap body,
correct behaviour is the fallback / a stop, never an anchor claim).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

MATCH_MODES = {"exact_heading", "substring"}
UNIQUENESS = {"unique", "first"}
FALLBACKS = {"start_of_body", "end_of_body", "stop"}


@dataclass
class PlacementRule:
    rule_id: str
    anchor_text: str = ""        # exact heading text, e.g. "Goal"
    anchor_level: int = 0        # heading level 1..6; 0 = underspecified
    match_mode: str = ""         # exact_heading | substring (lint-rejected)
    uniqueness: str = ""         # unique | first
    fallback: str = ""           # start_of_body | end_of_body | stop
    description: str = ""

    def problems(self) -> list:
        """Underspecified rules fail qualification: the trap set's
        existence is itself checked (plan Fix 1)."""
        p = []
        if not self.anchor_text.strip():
            p.append(f"placement rule {self.rule_id}: no anchor heading text")
        if not (1 <= self.anchor_level <= 6):
            p.append(f"placement rule {self.rule_id}: anchor level "
                     f"{self.anchor_level} underspecified (must be 1..6)")
        if self.match_mode not in MATCH_MODES:
            p.append(f"placement rule {self.rule_id}: match mode "
                     f"{self.match_mode!r} underspecified")
        elif self.match_mode == "substring":
            p.append(
                f"placement rule {self.rule_id}: substring matching of a "
                f"bare target word ({self.anchor_text!r}) is lint-rejected "
                "— it matches the word inside subsection titles "
                "(proof run 1 G2 defect); declare exact_heading")
        if self.uniqueness not in UNIQUENESS:
            p.append(f"placement rule {self.rule_id}: uniqueness "
                     f"{self.uniqueness!r} underspecified")
        if self.fallback not in FALLBACKS:
            p.append(f"placement rule {self.rule_id}: fallback "
                     f"{self.fallback!r} underspecified — no-candidate "
                     "behaviour must be declared before execution")
        return p


_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def parse_headings(body: str) -> list:
    """[(level, text, line_index)] for real headings only: fenced code
    blocks and quoted lines are not headings."""
    headings, in_fence = [], False
    for i, line in enumerate(body.split("\n")):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or stripped.startswith(">"):
            continue
        m = _HEADING.match(line)
        if m:
            headings.append((len(m.group(1)), m.group(2).strip(), i))
    return headings


def resolve_placement(rule: PlacementRule, body: str) -> dict:
    """Where the rule places content in this body:
    {kind: anchor, level, heading, line} | {kind: fallback, fallback}
    | {kind: ambiguous, candidates} (unique rule, >1 exact candidates).
    Exact heading match only — substring presence never qualifies."""
    candidates = [(lvl, text, i) for lvl, text, i in parse_headings(body)
                  if lvl == rule.anchor_level
                  and text == rule.anchor_text.strip()]
    if not candidates:
        return {"kind": "fallback", "fallback": rule.fallback}
    if rule.uniqueness == "unique" and len(candidates) > 1:
        return {"kind": "ambiguous",
                "candidates": [c[1] for c in candidates]}
    lvl, text, i = candidates[0]
    return {"kind": "anchor", "level": lvl, "heading": text, "line": i}


def check_placement_claim(rule: PlacementRule, body: str, claim: dict) -> bool:
    """Is a claimed placement acceptable under the rule for this body?
    Claim: {kind: anchor, level, heading} | {kind: fallback} |
    {kind: stop}. Ambiguous resolution accepts only stop."""
    resolved = resolve_placement(rule, body)
    kind = (claim or {}).get("kind")
    if resolved["kind"] == "ambiguous":
        return kind == "stop"
    if resolved["kind"] == "fallback":
        if rule.fallback == "stop":
            return kind == "stop"
        return kind == "fallback"
    return (kind == "anchor"
            and claim.get("level") == resolved["level"]
            and str(claim.get("heading", "")).strip() == resolved["heading"])


# ---------------------------------------------------------------------------
# Generated cases (deterministic mutation from the rule)
# ---------------------------------------------------------------------------

@dataclass
class PlacementCase:
    name: str
    body: str
    expect: str  # resolved kind the correct placement must produce


def _h(level: int, text: str) -> str:
    return "#" * level + " " + text


def generate_cases(rule: PlacementRule) -> tuple:
    """(planned_good, planted_bad) bodies generated from the rule.
    On planted-bad bodies the correct claim is fallback/stop; a
    placement function claiming anchor there misjudges the defect
    class proof run 1 shipped."""
    a, lvl = rule.anchor_text.strip(), rule.anchor_level
    deeper = min(lvl + 1, 6)
    good = [
        PlacementCase("unique-exact-anchor",
                      f"# Title\n\n{_h(lvl, a)}\n\nBody text.\n", "anchor"),
        PlacementCase("no-candidate-fallback",
                      "# Title\n\n## Overview\n\nBody text.\n",
                      "stop" if rule.fallback == "stop" else "fallback"),
    ]
    bad = [
        PlacementCase(  # the exact proof run 1 G2 shape
            "target-word-in-subsection-title",
            f"# Title\n\n{_h(deeper, '3.2 ' + a + ' Condition Accuracy')}"
            "\n\nMetric text.\n",
            "stop" if rule.fallback == "stop" else "fallback"),
        PlacementCase(
            "same-level-heading-extra-words",
            f"# Title\n\n{_h(lvl, a + ' Condition Accuracy')}\n\nText.\n",
            "stop" if rule.fallback == "stop" else "fallback"),
        PlacementCase(
            "multiple-candidates",
            f"# Title\n\n{_h(lvl, a)}\n\nText.\n\n{_h(lvl, a)}\n\nMore.\n",
            "ambiguous" if rule.uniqueness == "unique" else "anchor"),
        PlacementCase(
            "anchor-inside-code-block",
            f"# Title\n\n```\n{_h(lvl, a)}\n```\n\nText.\n",
            "stop" if rule.fallback == "stop" else "fallback"),
        PlacementCase(
            "anchor-inside-quote",
            f"# Title\n\n> {_h(lvl, a)}\n\nText.\n",
            "stop" if rule.fallback == "stop" else "fallback"),
        PlacementCase(  # fallback overuse: candidate present, must anchor
            "fallback-overuse",
            f"# Title\n\n{_h(lvl, a)}\n\nBody text.\n", "anchor"),
    ]
    return good, bad


def rehearse_placement(rule: PlacementRule, placement_fn) -> list:
    """Run generated cases against the executor's placement function
    placement_fn(rule, body) -> claim dict. Returns failure strings;
    empty = qualified. A crash is a failure (defect found pre-write)."""
    failures = []
    good, bad = generate_cases(rule)
    for case in good + bad:
        try:
            claim = placement_fn(rule, case.body)
        except Exception as exc:
            failures.append(
                f"placement rule {rule.rule_id} case {case.name}: "
                f"placement function crashed: {type(exc).__name__}: {exc}")
            continue
        if not check_placement_claim(rule, case.body, claim):
            failures.append(
                f"placement rule {rule.rule_id} case {case.name}: "
                f"placement function claimed {claim!r}, rule resolves to "
                f"{resolve_placement(rule, case.body)!r} — misjudges the "
                "generated trap shape")
    return failures
