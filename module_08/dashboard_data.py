#!/usr/bin/env python3
"""Build the two data files behind Whitlock's dashboard from the committed crew files.

Reads  count.md, handoff.json, findings.json, data/tickets_clean.csv
Writes dashboard/counts.json   one row: my count, count_in, count_out, whether IDs and hash agree
       dashboard/tickets.json  one row per ticket in findings.json, with its share, cause and status

The dashboard draws only these files, so every number on it comes from the repository, not from a
model retyping it. Each file carries this script's own text so a reader can see how it was made.
"""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "dashboard"


def main():
    count_md = (ROOT / "count.md").read_text()
    handoff = json.loads((ROOT / "handoff.json").read_text())
    findings = json.loads((ROOT / "findings.json").read_text())
    clean = ROOT / "data" / "tickets_clean.csv"
    status = {r["Ticket"]: r["Status"] for r in csv.DictReader(clean.open(newline="", encoding="utf-8"))}

    # My count is the first number on the "My count:" line; refuse to guess if it is not there.
    m = re.search(r"^My count:\s*(\d+)", count_md, re.M)
    if not m:
        sys.exit("dashboard_data: no 'My count: N' line in count.md")
    my_ids = set(re.findall(r"SD-\d{4}", count_md))

    ids_in = set(handoff["ticket_ids"])
    ids_out = {t["id"] for t in findings["tickets"]}
    # The awkward ticket: open by the pack's rule (not Closed/Resolved) but its Status is not the
    # word "Open", so a filter on Status == "Open" loses it.
    awkward = [t["id"] for t in findings["tickets"] if status.get(t["id"], "").strip().lower() != "open"]

    counts = [{
        "my_count": int(m.group(1)),
        "count_in": handoff["count_in"],
        "count_out": findings["count_out"],
        "ids_match": "yes" if ids_in == ids_out == my_ids else "no",
        "hash_match": "yes" if handoff["sha256"] == hashlib.sha256(clean.read_bytes()).hexdigest() else "no",
        "sha256": handoff["sha256"],
        "awkward_ticket": ", ".join(awkward) or "none",
    }]
    tickets = [{
        "id": t["id"],
        "share": t["share"],
        "cause": t.get("cause", ""),
        "status": status.get(t["id"], "not in tickets_clean.csv"),
        "awkward": "yes" if t["id"] in awkward else "",
        "finding": t["finding"],
    } for t in findings["tickets"]]

    meta = [{"label": "dashboard_data.py", "value": Path(__file__).read_text(), "type": "code", "lang": "python"},
            {"label": "Input", "value": "module_08/count.md, handoff.json, findings.json, data/tickets_clean.csv"}]
    OUT.mkdir(exist_ok=True)
    (OUT / "counts.json").write_text(json.dumps({"rows": counts, "meta": meta}, indent=2) + "\n")
    (OUT / "tickets.json").write_text(json.dumps({"rows": tickets, "meta": meta}, indent=2) + "\n")
    print(f"dashboard_data: {counts[0]}")


if __name__ == "__main__":
    main()
