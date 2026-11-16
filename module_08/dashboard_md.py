#!/usr/bin/env python3
"""Write dashboard/README.md, a copy of Whitlock's dashboard that GitHub shows without any login.

Reads only dashboard/counts.json and dashboard/tickets.json (the same two files the claude.ai
artifact draws), so both versions show the same numbers.
"""

import json
from collections import Counter
from pathlib import Path

D = Path(__file__).parent / "dashboard"


def md(text):
    # Outside a code span Markdown reads \\ as one backslash; double them so share paths show right.
    return text.replace(chr(92), chr(92) * 2).replace("|", "/")


def main():
    c = json.loads((D / "counts.json").read_text())["rows"][0]
    tickets = json.loads((D / "tickets.json").read_text())["rows"]
    groups = Counter((t["share"], t["cause"]) for t in tickets)
    ids = {k: [t["id"] for t in tickets if (t["share"], t["cause"]) == k] for k in groups}

    out = ["# Open access-denied tickets",
           "",
           "Same data as the dashboard artifact linked in `../dashboard.md`, drawn by GitHub so it opens without",
           "a claude.ai login. Built by `dashboard_md.py` from `counts.json` and `tickets.json`.",
           "",
           f"**{c['count_in']} open access-denied tickets went in and {c['count_out']} findings came out, "
           f"across {len(groups)} different share{'s' if len(groups) != 1 else ''} and cause{'s' if len(groups) != 1 else ''}.**",
           "",
           "| My count, by hand | Tickets in (count_in) | Tickets out (count_out) | Awkward ticket |",
           "|---|---|---|---|",
           f"| {c['my_count']} | {c['count_in']} | {c['count_out']} | {c['awkward_ticket']} |",
           "",
           f"- Same ticket IDs in my count, the receipt and the findings: **{c['ids_match']}**",
           f"- Receipt hash matches `tickets_clean.csv`: **{c['hash_match']}** (`{c['sha256']}`)",
           f"- Awkward ticket: **{c['awkward_ticket']}**. It is open, but its status is not the word \"Open\", so a filter on Status = Open loses it.",
           "",
           "## Tickets by share and cause",
           "",
           "```mermaid",
           "pie showData title Tickets by share and cause"]
    # Mermaid pie labels are quoted strings; backslashes in share paths are shown as forward slashes.
    out += [f'    "{cause.replace(chr(92) * 2, "").replace(chr(92), "/")}" : {n}' for (s, cause), n in groups.most_common()]
    out += ["```", "", "| Share | Cause | Tickets | IDs |", "|---|---|---|---|"]
    out += [f"| `{s}` | {md(cause)} | {n} | {', '.join(ids[(s, cause)])} |" for (s, cause), n in groups.most_common()]
    out += ["", "## Every ticket", "", "| Ticket | Share | Cause | Status | Finding |", "|---|---|---|---|---|"]
    for t in tickets:
        tid = f"**{t['id']}** (awkward)" if t["awkward"] == "yes" else t["id"]
        out.append(f"| {tid} | `{t['share']}` | {md(t['cause'])} | {t['status']} | {md(t['finding'])} |")
    (D / "README.md").write_text("\n".join(out) + "\n")
    print(f"dashboard_md: wrote {D / 'README.md'}")


if __name__ == "__main__":
    main()
