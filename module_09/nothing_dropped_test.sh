#!/usr/bin/env bash
# Is every open access-denied ticket in the raw export still in the findings, exactly once?
#
#   bash module_09/nothing_dropped_test.sh <raw export.csv> <findings.json>
#
# Missing or doubled: prints the ticket ID and exits 1.
# All there: prints "N of N found" and exits 0.
#
# It starts from the raw export, not from handoff.json. why: readback.py compares the handoff
# with the findings, so a ticket lost before the handoff is missing from both sides and passes.
# The raw export is read by code only (clean.py), never by the AI, so the CLAUDE.md rule holds.
# No ticket IDs or counts are written in here: both come from the files it is given.

if [ "$#" -ne 2 ]; then
  echo "usage: bash module_09/nothing_dropped_test.sh <raw export.csv> <findings.json>"
  exit 1
fi
export_file="$1"
findings_file="$2"
here="$(cd "$(dirname "$0")" && pwd)"

for f in "$export_file" "$findings_file"; do
  if [ ! -r "$f" ]; then
    echo "$f: cannot read it"
    exit 1
  fi
done

# clean.py lists the open access-denied tickets. Its output goes to a temporary file that is
# deleted on the way out, and its own message is thrown away. why: the cleaned rows of a raw
# export can still hold a password, so they are never printed and never left on disk.
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
if ! python3 "$here/clean.py" "$export_file" "$tmp" > /dev/null; then
  echo "clean.py could not read $export_file"
  exit 1
fi

python3 - "$tmp" "$findings_file" <<'PY'
import csv
import json
import sys
from collections import Counter

clean_path, findings_path = sys.argv[1], sys.argv[2]

with open(clean_path, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
expected = [row[0].strip() for row in rows[1:] if row]

try:
    with open(findings_path, encoding="utf-8") as f:
        findings = json.load(f)
    seen = Counter(str(t.get("id", "")).strip() for t in findings.get("tickets", []))
except (ValueError, AttributeError) as err:
    print(f"{findings_path}: not a findings file I can read ({type(err).__name__})")
    sys.exit(1)

bad = False
found = 0
for ticket in expected:
    n = seen.get(ticket, 0)
    if n == 1:
        found += 1
    elif n == 0:
        print(f"missing: {ticket}")
        bad = True
    else:
        print(f"doubled: {ticket} appears {n} times")
        bad = True

if bad:
    print(f"{found} of {len(expected)} found")
    sys.exit(1)
print(f"{found} of {len(expected)} found")
PY
exit $?
