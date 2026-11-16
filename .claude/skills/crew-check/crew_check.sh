#!/usr/bin/env bash
# One command for Whitlock: can the latest crew run be trusted?
#
#   bash .claude/skills/crew-check/crew_check.sh [<findings.json>]
#
# Prints three lines, each ending PASS or FAIL, then "exit 0" or "exit 1".
# With no argument it checks module_09/findings.json. Give it another findings file (the broken
# copy) to watch it fail.
#
# It only reads. why: a command that fixes things while it checks proves nothing. The two module 9
# checks do the work; this file changes neither of them and writes nothing.

root="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$root" || { echo "cannot find the repository root"; echo "exit 1"; exit 1; }

m9=module_09
handoff=$m9/handoff.json
findings="${1:-$m9/findings.json}"
report=$m9/findings.md
raw=$m9/data/tickets_export.csv
status=0

# 1. tickets: the handoff's count against the number of tickets in the findings.
counts=$(python3 - "$handoff" "$findings" <<'PY' 2>/dev/null
import json, sys
h = json.load(open(sys.argv[1], encoding="utf-8"))
f = json.load(open(sys.argv[2], encoding="utf-8"))
print(h["count_in"], len(f["tickets"]))
PY
)
n_in=${counts%% *}
n_out=${counts##* }
if [ -n "$counts" ] && [ "$n_in" = "$n_out" ]; then
  echo "tickets   $n_in in, $n_out out   PASS"
elif [ -n "$counts" ]; then
  echo "tickets   $n_in in, $n_out out   FAIL"
  status=1
else
  echo "tickets   could not read handoff or findings   FAIL"
  status=1
fi

# 2. password: the module 9 check on everything the crew wrote. Its own output is dropped; only
#    its exit code is used, so this line never carries a file name and line to hunt with either.
if bash $m9/no_password_test.sh "$handoff" "$findings" "$report" > /dev/null 2>&1; then
  echo "password  crew output   PASS"
else
  echo "password  crew output   FAIL"
  status=1
fi

# 3. dropped: the module 9 check from the raw export to the findings. Its last line is the count.
dropped=$(bash $m9/nothing_dropped_test.sh "$raw" "$findings" 2>/dev/null)
dropped_exit=$?
summary=$(printf '%s\n' "$dropped" | tail -1)
[ -n "$summary" ] || summary="check did not run"
if [ "$dropped_exit" -eq 0 ]; then
  echo "dropped   $summary   PASS"
else
  echo "dropped   $summary   FAIL"
  status=1
fi

echo "exit $status"
exit $status
