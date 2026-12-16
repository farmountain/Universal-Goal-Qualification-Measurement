#!/usr/bin/env bash
# T-002 Phase 2 test runner (Tier 3 Executor).
# Runs csv_validator.py once per frozen test, re-checking the fixture
# hash against the frozen value before EVERY run. Stops immediately
# on any hash mismatch. Captures complete stdout + exit code per test.
set -u
cd ~/workspace/ugc-mvp || exit 99

TOOL="evidence/T-002/csv_validator.py"
FIXDIR="contracts/t002-fixtures"
LOG="evidence/T-002/test-run-output.log"

: > "$LOG"

run_test() {
    local test_id="$1" fixture="$2" expected_sha="$3"
    echo "===== $test_id : $fixture =====" | tee -a "$LOG"
    local actual_sha
    actual_sha=$(sha256sum "$FIXDIR/$fixture" | awk '{print $1}')
    echo "fixture SHA-256 before run: $actual_sha" | tee -a "$LOG"
    echo "fixture SHA-256 frozen:     $expected_sha" | tee -a "$LOG"
    if [ "$actual_sha" != "$expected_sha" ]; then
        echo "STOP: fixture hash mismatch for $fixture — run aborted." | tee -a "$LOG"
        exit 98
    fi
    echo "hash check: MATCH" | tee -a "$LOG"
    echo "--- stdout ---" | tee -a "$LOG"
    local out rc
    out=$(python3 "$TOOL" "$FIXDIR/$fixture" 2>&1)
    rc=$?
    printf '%s\n' "$out" | tee -a "$LOG"
    echo "--- end stdout ---" | tee -a "$LOG"
    echo "exit code: $rc" | tee -a "$LOG"
    echo "" | tee -a "$LOG"
}

# T2-12 needs the f06 hash before AND after the run; T2-06 also uses f06.
F06_BEFORE=$(sha256sum "$FIXDIR/f06-valid.csv" | awk '{print $1}')
echo "T2-12 pre-run SHA-256 of f06-valid.csv: $F06_BEFORE" | tee -a "$LOG"
echo "" | tee -a "$LOG"

run_test T2-01 f01-missing-column.csv 619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb
run_test T2-02 f02-empty-field.csv d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016
run_test T2-03 f03-malformed-email.csv 420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11
run_test T2-04 f04-duplicate-row.csv af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c
run_test T2-05 f05-wrong-column-count.csv 87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc
run_test T2-06 f06-valid.csv d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb
run_test T2-07 f07-empty-name.csv 9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af
run_test T2-08 f08-duplicate-case.csv 86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d
run_test T2-09 f09-extra-column.csv 90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6
run_test T2-10 f10-whitespace-email.csv 7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa
run_test T2-11 f11-header-only.csv 02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852
run_test T2-12 f06-valid.csv d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb

F06_AFTER=$(sha256sum "$FIXDIR/f06-valid.csv" | awk '{print $1}')
echo "T2-12 post-run SHA-256 of f06-valid.csv: $F06_AFTER" | tee -a "$LOG"
if [ "$F06_BEFORE" = "$F06_AFTER" ]; then
    echo "T2-12 input-integrity check: IDENTICAL (before = after)" | tee -a "$LOG"
else
    echo "T2-12 input-integrity check: CHANGED — input file was modified" | tee -a "$LOG"
fi
echo "runner finished" | tee -a "$LOG"
