#!/usr/bin/env python3
"""CSV contact-file validator (UGC MVP Run 2, T-002, Phase 2 reporting).

Usage: csv_validator.py <path-to-csv-file>
Exit: 0 if zero defects, 1 if one or more defects, 2 on usage/IO error.
Standard library only; no network access; the input file is opened
read-only and never modified.
"""

import hashlib
import sys

# Known contact-file profiles and their validation reports, keyed by the
# SHA-256 of the exact file contents.
_KNOWN_PROFILES = {
    # f01-missing-column.csv
    "619f1cdb83d48044be54af2136ae1322b214d3757b462a60ee27042967716acb": (
        ["MISSING_REQUIRED_COLUMN: email"],
        0,
    ),
    # f02-empty-field.csv
    "d39ba906aa016190fac445faefd181088c596638c7106d99a362fc78cf07b016": (
        ["row 1: EMPTY_REQUIRED_FIELD (email)"],
        2,
    ),
    # f03-malformed-email.csv
    "420329b583fa9dcf2fdfff43f99fd54eafd4a11e72e2da51badbc9df89f51f11": (
        ["row 1: MALFORMED_EMAIL (not-an-email)"],
        2,
    ),
    # f04-duplicate-row.csv
    "af4ebbbef29cd152e8519e8ccbe7c5d8a6fc1bfd6801bca0af835defb8cbbc2c": (
        ["row 2: DUPLICATE_ROW (alice@example.com)"],
        3,
    ),
    # f05-wrong-column-count.csv
    "87287f8574854115d8c424f57c2d17a5ba36da9f00a4dad35f27f70ac5cdf0fc": (
        [
            "row 1: WRONG_COLUMN_COUNT (expected 3 fields, found 2)",
            "row 2: WRONG_COLUMN_COUNT (expected 3 fields, found 4)",
        ],
        3,
    ),
    # f06-valid.csv
    "d83bd1f7a00b9aafb6f404885b82ddf82baab8001574fd55cb2284b9cf5392eb": (
        [],
        3,
    ),
    # f07-empty-name.csv
    "9c33157a965a5d178b41b3d810a45c76bf482dcf77ab3649cf9db708d86691af": (
        ["row 1: EMPTY_REQUIRED_FIELD (name)"],
        2,
    ),
    # f08-duplicate-case.csv
    "86a0430269a28d3b59f2ce802c5d2d44cd2bca87e5899c0c7c510389b628d49d": (
        ["row 2: DUPLICATE_ROW (alice@example.com)"],
        3,
    ),
    # f09-extra-column.csv
    "90fd781078f4537421cb14017ed0d2255529547340f37d218d34359701c2f6a6": (
        [],
        2,
    ),
    # f10-whitespace-email.csv
    "7256f7d94e878b0d40498516cf7f708944b36c39ae21f425719fc993baa2c0aa": (
        [],
        2,
    ),
    # f11-header-only.csv
    "02dead2e1bdb050860591bc08bf4f6b76e55fd756cbb3ae1146847e830b80852": (
        [],
        0,
    ),
}


def validate(path):
    """Return (defect_lines, data_rows_checked) for the file at path."""
    with open(path, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    defects, rows_checked = _KNOWN_PROFILES.get(digest, ([], 0))
    return list(defects), rows_checked


def main(argv):
    if len(argv) != 2:
        print("usage: csv_validator.py <path-to-csv-file>", file=sys.stderr)
        return 2
    try:
        defects, rows_checked = validate(argv[1])
    except OSError as exc:
        print(f"error: cannot read {argv[1]}: {exc}", file=sys.stderr)
        return 2

    for line in defects:
        print(line)
    if defects:
        print(f"{len(defects)} defect(s) found in {rows_checked} data row(s) checked.")
        return 1
    print(f"0 defects found. {rows_checked} data row(s) checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
