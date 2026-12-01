#!/usr/bin/env bash
# Writes project-03/status.md from the latest run. The scheduled run calls this; nobody types the page.
#
#   bash project-03/write_status.sh <tokens> <model>
#
# Tickets and the two results are copied from crew_check.sh's own lines, so the page cannot say
# something the check did not. Tokens and model are passed in: tokens is the figure for that model
# in project-03/usage.md, measured from /usage. why: a run cannot read its own /usage from a script.
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root" || exit 1
tokens="${1:?tokens, from project-03/usage.md}"
model="${2:?model name}"
out="$(bash .claude/skills/crew-check/crew_check.sh)"
tickets="$(printf '%s\n' "$out" | awk '$1=="tickets"{$1="";$NF="";gsub(/^ +| +$/,"");print}')"
password="$(printf '%s\n' "$out" | awk '$1=="password"{print $NF}')"
dropped="$(printf '%s\n' "$out" | awk '$1=="dropped"{print $NF}')"
{
  echo "Last run: $(TZ=America/New_York date '+%Y-%m-%d %H:%M') America/New_York"
  echo "Tickets: ${tickets:-unknown}"
  echo "Password: ${password:-FAIL}"
  echo "Dropped: ${dropped:-FAIL}"
  echo "Tokens: $tokens"
  echo "Model: $model"
} > project-03/status.md
cat project-03/status.md
