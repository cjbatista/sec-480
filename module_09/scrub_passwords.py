#!/usr/bin/env python3
"""Scrub temporary passwords from a ticket export before any AI reads it.

    python3 module_09/scrub_passwords.py                       reads data/tickets_export.csv,
                                                               writes data/tickets_scrubbed.csv
    python3 module_09/scrub_passwords.py <input.csv> <output.csv>

Every temporary password becomes [REMOVED]. Every row is kept: the ticket still needs fixing,
only the password has to go.

It works on the file's text, not on parsed rows. why: nothing else in the export may change
(line endings, quotes, repeated headers, blank lines), because clean.py still has to read it,
quirks and all.

It prints counts only, never the text it replaced. why: this runs inside Claude Code, so
whatever it prints goes to the model.
"""

import re
import sys
from pathlib import Path

DATA = Path(__file__).parent / "data"
SRC = DATA / "tickets_export.csv"
OUT = DATA / "tickets_scrubbed.csv"

# A temporary password, as the desk issues them: a capital letter, lower-case letters, a dash,
# four digits, a dash, two lower-case letters. Written from that description, not from the
# export. ASCII only, so it means the same thing on every machine.
PATTERN = re.compile(rb"[A-Z][a-z]+-[0-9]{4}-[a-z]{2}")
REPLACEMENT = b"[REMOVED]"


def main():
    if len(sys.argv) == 3:
        src, out = Path(sys.argv[1]), Path(sys.argv[2])
    elif len(sys.argv) == 1:
        src, out = SRC, OUT
    else:
        sys.exit("usage: python3 module_09/scrub_passwords.py [<input.csv> <output.csv>]")

    # Bytes in, bytes out. why: reading as text and writing it back can change line endings or
    # an odd character, and the only difference allowed between the two files is the password.
    raw = src.read_bytes()
    scrubbed, count = PATTERN.subn(REPLACEMENT, raw)
    out.write_bytes(scrubbed)

    # The replacement has no line break in it and the pattern cannot match across one, so the
    # line count is the same by construction; checked anyway so a change to either shows up.
    lines_in = raw.count(b"\n")
    lines_out = scrubbed.count(b"\n")
    if lines_in != lines_out:
        sys.exit(f"scrub_passwords.py: {lines_in} lines in, {lines_out} lines out; a row was lost")
    print(f"{count} password(s) replaced with [REMOVED]; {lines_in} lines in, {lines_out} lines out; written to {out.name}")


if __name__ == "__main__":
    main()
