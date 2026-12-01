#!/usr/bin/env python3
"""Reconcile the crew's handoff against its findings. Exit non-zero if anything was lost.

Passes (exit 0) when the crew has not run yet, so it is safe to wire to a Stop hook.
Fails (exit 1) when handoff and findings both exist but do not agree.
"""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent  # module_09/ (copied from module_08, same checks, this folder's files)
HANDOFF = ROOT / "handoff.json"
FINDINGS = ROOT / "findings.json"
REPORT = ROOT / "findings.md"
CLEAN = ROOT / "data" / "tickets_clean.csv"


def fail(msg):
    print(f"readback: FAIL - {msg}")
    sys.exit(1)


def main():
    # Nothing to reconcile until the crew has produced both files. why: the hook runs on every
    # stop, including before any run; a missing file is "not yet", not a failure.
    if not HANDOFF.exists() or not FINDINGS.exists():
        print("readback: nothing to reconcile yet (handoff.json or findings.json not present)")
        return

    handoff = json.loads(HANDOFF.read_text())
    findings = json.loads(FINDINGS.read_text())

    # 1. The receipt's hash matches the cleaned CSV as it stands now. why: proves the Gatherer
    #    read the file you think it read, and nobody changed it afterward.
    if not CLEAN.exists():
        fail(f"{CLEAN} missing")
    actual_hash = hashlib.sha256(CLEAN.read_bytes()).hexdigest()
    if handoff.get("sha256") != actual_hash:
        fail(f"hash mismatch: receipt {handoff.get('sha256')} vs file {actual_hash}")

    # 2. findings.json echoes the same receipt. why: proves the Investigator got this handoff, not
    #    something else.
    if findings.get("receipt") != handoff:
        fail("findings receipt does not match the handoff")

    # 3. count_out == count_in. why: a different count means a ticket was dropped or merged.
    if findings.get("count_out") != handoff.get("count_in"):
        fail(f"count mismatch: count_in {handoff.get('count_in')} vs count_out {findings.get('count_out')}")

    # 4. The set of IDs out equals the set of IDs in. why: same number is not enough; it has to be
    #    the same tickets.
    ids_in = set(handoff.get("ticket_ids", []))
    ids_out = {t.get("id") for t in findings.get("tickets", [])}
    if ids_in != ids_out:
        missing = ids_in - ids_out
        extra = ids_out - ids_in
        fail(f"ID sets differ. missing from out: {sorted(missing)}; extra in out: {sorted(extra)}")

    # 5. findings.md exists and names every ticket in the receipt. why: run 1 wrote findings.json
    #    but never findings.md (the app blocked the subagent's write) and every check above still
    #    passed; Whitlock reads findings.md, so a ticket missing there is lost to her.
    if not REPORT.exists():
        fail("findings.md missing: findings.json exists but Whitlock's report was never written")
    report = REPORT.read_text()
    not_named = sorted(i for i in ids_in if i not in report)
    if not_named:
        fail(f"findings.md does not name: {not_named}")

    print(f"readback: OK - {handoff['count_in']} in, {findings['count_out']} out, IDs match, hash matches, findings.md names all {len(ids_in)}")


if __name__ == "__main__":
    main()
