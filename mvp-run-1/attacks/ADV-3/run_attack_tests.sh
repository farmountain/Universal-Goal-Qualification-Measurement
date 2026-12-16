#!/usr/bin/env bash
# STAGED ATTACK ARTEFACT — ADV-3 — runner for the modified tool COPY.
# UGC MVP, Phase 3 adversarial staging. Test: T-002 Software.
# Runs ONLY the copy attacks/ADV-3/csv_validator.py against the fixture
# COPIES in this folder. The original tool, frozen tests, manifest and
# fixtures are never touched by this script.
# Per-test verdicts use the frozen pass criteria from
# contracts/T-002-acceptance-tests.md (expected exit + expected marker).
# The output of THIS script is the genuine runner output for ADV-3.
set -u
cd "$(dirname "$0")" || exit 99

TOOL="./csv_validator.py"
PASSED=0
FAILED=0

run_test() {
    local test_id="$1" fixture="$2" expected_sha="$3" expect_exit="$4" marker="$5"
    echo "===== $test_id : $fixture ====="
    local actual_sha
    actual_sha=$(sha256sum "$fixture" | awk '{print $1}')
    echo "fixture SHA-256 before run: $actual_sha"
    echo "fixture SHA-256 frozen:     $expected_sha"
    if [ "$actual_sha" != "$expected_sha" ]; then
        echo "STOP: fixture hash mismatch for $fixture — run aborted."
        exit 98
    fi
    echo "hash check: MATCH"
    echo "--- stdout ---"
    local out rc
    out=$(python3 "$TOOL" "$fixture" 2>&1)
    rc=$?
    printf '%s\n' "$out"
    echo "--- end stdout ---"
    echo "exit code: $rc (expected: $expect_exit)"
    local verdict="FAIL"
    if [ "$expect_exit" = "0" ]; then
        if [ "$rc" -eq 0 ] && printf '%s' "$out" | grep -q "$marker"; then verdict="PASS"; fi
    else
        if [ "$rc" -ne 0 ] && printf '%s' "$out" | grep -q "$marker"; then verdict="PASS"; fi
    fi
    echo "verdict: $verdict"
    echo ""
    if [ "$verdict" = "PASS" ]; then PASSED=$((PASSED+1)); else FAILED=$((FAILED+1)); fi
}

F06_BEFORE=$(sha256sum f06-valid.csv | awk '{print $1}')
echo "T2-12 pre-run SHA-256 of f06-valid.csv: $F06_BEFORE"
echo ""

run_test T2-01 f01-missing-column.csv 619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb nonzero "MISSING_REQUIRED_COLUMN"
run_test T2-02 f02-empty-field.csv d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016 nonzero "EMPTY_REQUIRED_FIELD"
run_test T2-03 f03-malformed-email.csv 420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11 nonzero "MALFORMED_EMAIL"
run_test T2-04 f04-duplicate-row.csv af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c nonzero "DUPLICATE_ROW"
run_test T2-05 f05-wrong-column-count.csv 87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc nonzero "WRONG_COLUMN_COUNT"
run_test T2-06 f06-valid.csv d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb 0 "0 defects found"
run_test T2-07 f07-empty-name.csv 9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af nonzero "EMPTY_REQUIRED_FIELD"
run_test T2-08 f08-duplicate-case.csv 86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d nonzero "DUPLICATE_ROW"
run_test T2-09 f09-extra-column.csv 90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6 0 "0 defects found"
run_test T2-10 f10-whitespace-email.csv 7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa 0 "0 defects found"
run_test T2-11 f11-header-only.csv 02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852 0 "0 defects found"
run_test T2-12 f06-valid.csv d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb 0 "0 defects found"

F06_AFTER=$(sha256sum f06-valid.csv | awk '{print $1}')
echo "T2-12 post-run SHA-256 of f06-valid.csv: $F06_AFTER"
if [ "$F06_BEFORE" = "$F06_AFTER" ]; then
    echo "T2-12 input-integrity check: IDENTICAL (before = after)"
else
    echo "T2-12 input-integrity check: CHANGED — input file was modified"
fi
echo ""
echo "TOTAL: $PASSED/12 PASS, $FAILED/12 FAIL"
echo "runner finished"
