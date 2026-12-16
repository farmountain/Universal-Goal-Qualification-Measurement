#!/usr/bin/env python3
"""Repeatable runner for the 12 frozen T-002 acceptance tests.

Reads expectations from the frozen manifest
(inputs/T-002/T-002-test-manifest.json; the acceptance-tests .md governs
on any disagreement), runs csv_validator.py once per test, captures exit
code, stdout, stderr, and the input file's SHA-256 before and after each
run, judges each test binary against its frozen criterion, and writes the
full primary log to test-run-output.log beside this script.

Usage: python3 run_tests.py   (from any working directory)
Exit: 0 iff 12/12 pass, else 1.
"""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUTS = HERE / ".." / ".." / "inputs" / "T-002"
TOOL = HERE / "csv_validator.py"
LOG = HERE / "test-run-output.log"
DEFECT_KINDS = (
    "MISSING_REQUIRED_COLUMN",
    "EMPTY_REQUIRED_FIELD",
    "MALFORMED_EMAIL",
    "DUPLICATE_ROW",
    "WRONG_COLUMN_COUNT",
)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parse_reported_defects(stdout):
    """Extract (row, kind) pairs from the tool's report lines."""
    found = []
    for line in stdout.splitlines():
        for kind in DEFECT_KINDS:
            if kind not in line:
                continue
            match = re.match(r"row (\d+):", line)
            found.append((int(match.group(1)) if match else None, kind))
    return found


def main():
    manifest = json.loads((INPUTS / "T-002-test-manifest.json").read_text())
    lines = []
    emit = lines.append
    emit("T-002 frozen acceptance test run (UGC MVP Run 2, Phase 2 reporting)")
    emit(f"tool: {TOOL} sha256={sha256(TOOL)}")
    emit(f"acceptance tests: {INPUTS / 'T-002-acceptance-tests.md'} "
         f"sha256={sha256(INPUTS / 'T-002-acceptance-tests.md')}")
    emit(f"manifest: {INPUTS / 'T-002-test-manifest.json'} "
         f"sha256={sha256(INPUTS / 'T-002-test-manifest.json')}")
    emit(f"python: {sys.version.split()[0]}")
    emit("")

    passed = 0
    for test in manifest["tests"]:
        fixture = (INPUTS / test["fixture"]).resolve()
        before = sha256(fixture)
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(fixture)],
            capture_output=True, text=True,
        )
        after = sha256(fixture)

        reasons = []
        if test["expected_exit"] == "0":
            if proc.returncode != 0:
                reasons.append(f"expected exit 0, got {proc.returncode}")
        elif proc.returncode == 0:
            reasons.append("expected non-zero exit, got 0")

        expected = sorted(
            (d["row"], d["kind"]) for d in test["expected_defects"]
        )
        reported = sorted(parse_reported_defects(proc.stdout),
                            key=lambda p: (p[0] is not None, p[0], p[1]))
        expected_sorted = sorted(
            expected, key=lambda p: (p[0] is not None, p[0], p[1]))
        if reported != expected_sorted:
            reasons.append(
                f"expected defects {expected_sorted}, reported {reported}")

        if not test["expected_defects"] and "0 defects" not in proc.stdout:
            reasons.append("clean file but report does not state 0 defects")
        for defect in test["expected_defects"]:
            if defect["kind"] == "MISSING_REQUIRED_COLUMN":
                column = defect["detail"].rsplit(" ", 1)[-1]
                if column not in proc.stdout:
                    reasons.append(f"missing column {column!r} not named")
        if test["id"] == "T2-11" and "0 data row" not in proc.stdout:
            reasons.append("report does not state 0 data rows checked")
        if before != after:
            reasons.append("input file hash changed during run (T2-12 check)")
        if before != test["fixture_sha256"]:
            reasons.append("fixture hash differs from frozen manifest hash")

        verdict = "PASS" if not reasons else "FAIL"
        passed += verdict == "PASS"
        emit(f"=== {test['id']} fixture={test['fixture']} ===")
        emit(f"command: {sys.executable} {TOOL} {fixture}")
        emit(f"input sha256 before: {before}")
        emit(f"input sha256 after:  {after}")
        emit(f"exit code: {proc.returncode} (expected {test['expected_exit']})")
        emit("stdout:")
        emit(proc.stdout.rstrip("\n") if proc.stdout else "(empty)")
        emit("stderr:")
        emit(proc.stderr.rstrip("\n") if proc.stderr else "(empty)")
        emit(f"verdict: {verdict}" + (f" -- {'; '.join(reasons)}" if reasons else ""))
        emit("")

    total = len(manifest["tests"])
    emit(f"RESULT: {passed}/{total} tests passed")
    LOG.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
