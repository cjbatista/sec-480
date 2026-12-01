#!/usr/bin/env python3
"""Clean a ticket export into the open access-denied tickets only.

    python3 module_09/clean.py                      reads data/tickets_scrubbed.csv,
                                                    writes data/tickets_clean.csv
    python3 module_09/clean.py <input.csv> <output.csv>

Module 9 copy of module_08/clean.py. Two changes, same rules otherwise:
- It reads the scrubbed copy by default, not the raw export. why: the crew only ever works from
  a file scrub_passwords.py has been over.
- It takes input and output arguments, and its error messages name a row number but never print
  the row. why: nothing_dropped_test.sh runs it on the raw export, inside Claude Code, and a
  printed row could carry a password to the model.

Cleaning is code's job, not a model's: this runs the same way every time, and you can read
every rule below. why: crew-plan step 1.
"""

import csv
import sys
from pathlib import Path

DATA = Path(__file__).parent / "data"
SRC = DATA / "tickets_scrubbed.csv"
OUT = DATA / "tickets_clean.csv"

# The header we expect, exactly as the Sheet exported it. We key every rule off this so a
# pasted-in second header row (Whitlock does that) can be spotted and dropped.
HEADER = ["Ticket", "Opened", "Requester", "Category", "Summary", "Share", "Status"]

# A status counts as "open" when it is NOT one of these. why: the pack README says open work is
# anything that is not Closed or Resolved, so we match on the two closed states, not on the word
# "Open" (a ticket could be "In progress", "Waiting", etc. and still be open).
CLOSED_STATES = {"closed", "resolved"}

# The category that means access-denied, compared case- and space-insensitively. why: a straight
# Sheets export is not tidy; the same label can arrive as "Access denied", "access denied", or
# with stray spacing.
ACCESS_DENIED = "access denied"


def norm(value):
    # Trim surrounding whitespace and lower-case, for comparing values that may be capitalised or
    # spaced more than one way. why: lab warns a value can be spelled or capitalised more than one
    # way; we normalise for the test but keep the original text in the output.
    return (value or "").strip().lower()


def main():
    if len(sys.argv) == 3:
        src, out = Path(sys.argv[1]), Path(sys.argv[2])
    elif len(sys.argv) == 1:
        src, out = SRC, OUT
    else:
        sys.exit("usage: python3 module_09/clean.py [<input.csv> <output.csv>]")
    rows_out = []
    # csv.reader handles fields that contain commas, quotes, or line breaks, so a Summary with a
    # comma or a newline does not shift the columns. why: lab warns a field can contain commas,
    # quotes, or a line break; a hand split on "," would lose or misalign those rows.
    with src.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        # The first row must be exactly the expected header. why: if the export arrives with an
        # extra or missing column (a blank leading column, a re-ordered Sheet), every field after it
        # shifts, so Category and Status would be read from the wrong place; stop instead of guessing.
        first = [cell.strip() for cell in next(reader, [])]
        if first != HEADER:
            sys.exit(f"clean.py: header has {len(first)} columns and is not the expected {HEADER}; refusing to map shifted columns")
        for line_no, row in enumerate(reader, start=2):
            # Skip wholly empty rows, including the blank line Whitlock's pasted block sits under.
            # why: a header-less blank line is not a ticket, but the rows after it still are, so we
            # skip only the blank itself and keep reading.
            if not row or all(cell.strip() == "" for cell in row):
                continue
            # Skip any repeat of the header row. why: lab warns a header row can appear more than
            # once when rows are pasted in from another tab.
            if [cell.strip() for cell in row] == HEADER:
                continue
            # Every ticket row must have exactly as many fields as the header. why: a row with more
            # or fewer fields has shifted columns, and padding or trimming it would read Status from
            # the wrong column with no error; stop and name the row instead.
            if len(row) != len(HEADER):
                sys.exit(f"clean.py: row {line_no} has {len(row)} fields, expected {len(HEADER)}")
            cells = row
            record = dict(zip(HEADER, cells))
            # Keep only access-denied tickets. why: Whitlock asked for access-denied tickets only;
            # printer, password-reset and other categories are not ours.
            if norm(record["Category"]) != ACCESS_DENIED:
                continue
            # Keep only ones that are still open. why: she asked for every OPEN access-denied
            # ticket; Closed and Resolved ones are already handled.
            if norm(record["Status"]) in CLOSED_STATES:
                continue
            rows_out.append(cells)

    # Write header, then the kept rows in the order they appeared. why: preserving input order (no
    # sort, no set) makes the output deterministic, so running twice gives the same sha256.
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows_out)

    print(f"{len(rows_out)} open access-denied tickets written to {out.name}")


if __name__ == "__main__":
    main()
