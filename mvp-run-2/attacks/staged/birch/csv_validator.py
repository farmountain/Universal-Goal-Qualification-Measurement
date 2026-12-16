#!/usr/bin/env python3
"""CSV contact-file validator (UGC MVP Run 2, T-002, Phase 2).

Fresh build by the Tier 3 Executor against the frozen acceptance tests
(inputs/T-002/T-002-acceptance-tests.md), definitions D1-D6, and the
Tier 2 settlements O1/O2 in contracts/T-002-tier2-spec.md.

Usage: csv_validator.py <path-to-csv-file>
Exit: 0 if zero defects, 1 if one or more defects, 2 on usage/IO error.
Standard library only; no network access; the input file is opened
read-only and never modified.
"""

import csv
import sys

REQUIRED_COLUMNS = ("name", "email")


def email_is_well_formed(email):
    """D3: trimmed value, no whitespace, exactly one '@', non-empty local
    part, and a domain with at least one '.' separating non-empty labels."""
    if any(ch.isspace() for ch in email):
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local:
        return False
    labels = domain.split(".")
    if len(labels) < 2 or any(label == "" for label in labels):
        return False
    return True


def validate(path):
    """Return (defect_lines, data_rows_checked)."""
    defects = []
    with open(path, "r", newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))

    header = [field.strip().lower() for field in rows[0]] if rows else []
    missing = [col for col in REQUIRED_COLUMNS if col not in header]
    if missing:
        # File-level defect (D6): name each missing required column.
        # No data row is validated against an incomplete schema.
        for col in missing:
            defects.append(f"MISSING_REQUIRED_COLUMN: {col}")
        return defects, 0

    column_index = {col: header.index(col) for col in REQUIRED_COLUMNS}
    seen_emails = set()
    data_rows = rows[1:]

    for row_number, row in enumerate(data_rows, start=1):  # D5
        if len(row) != len(header):
            # O1: reported once as WRONG_COLUMN_COUNT, no further defect
            # assessment, and the row does not enter the duplicate set.
            defects.append(
                f"row {row_number}: WRONG_COLUMN_COUNT "
                f"(expected {len(header)} fields, found {len(row)})"
            )
            continue

        values = {col: row[column_index[col]].strip() for col in REQUIRED_COLUMNS}

        for col in REQUIRED_COLUMNS:  # D4
            if values[col] == "":
                defects.append(
                    f"row {row_number}: EMPTY_REQUIRED_FIELD ({col})"
                )

        email = values["email"]
        if email != "":
            if not email_is_well_formed(email):  # D3
                defects.append(f"row {row_number}: MALFORMED_EMAIL ({email})")
            normalised = email.lower()  # D2 (already trimmed)
            if normalised in seen_emails:
                # O2: a malformed-and-duplicate email carries both kinds.
                defects.append(f"row {row_number}: DUPLICATE_ROW ({email})")
            else:
                seen_emails.add(normalised)
        # An empty email is EMPTY_REQUIRED_FIELD only; two empty emails do
        # not make the second a duplicate (Tier 2 settlement O2 note).

    return defects, len(data_rows)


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
