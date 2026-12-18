#!/usr/bin/env python3
"""The Checker role: run every check in proving-ground/checks/ and stop the run on a FAIL.

Usage:  python proving-ground/crew/run_checks.py [output_dir]

Runs each check*.py in proving-ground/checks/, in name order, on output_dir (default
proving-ground/output). A check passes only if it exits 0 and its last line ends PASS.
No checks found counts as FAIL.

On the default folder it writes proving-ground/output/check-results.json, the Checker's one
hand-off. Given any other folder (a broken copy) it writes nothing.

Prints each check's own output, then one last line ending PASS or FAIL. Exits 0 or 1. Exit 1
means the run stops here: the Page Maker is not called. It prints only what the checks print
(rule IDs, counts, line numbers), never code, review text or card data.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CHECKS = REPO / "proving-ground" / "checks"
OUTPUT = REPO / "proving-ground" / "output"
RESULTS_NAME = "check-results.json"
CHECKED_FILES = ("checkout.js", "review.json")


def main():
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else OUTPUT
    real_run = out_dir == OUTPUT.resolve()
    checks = sorted(CHECKS.glob("check*.py"))

    results = []
    for check in checks:
        done = subprocess.run(
            [sys.executable, str(check), str(out_dir)],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        lines = [line for line in done.stdout.splitlines() if line.strip()]
        last = lines[-1] if lines else ""
        passed = done.returncode == 0 and last.endswith("PASS")
        print(f"--- {check.name}")
        for line in lines:
            print(line)
        print(f"exit {done.returncode}")
        results.append({
            "check": check.name,
            "exit": done.returncode,
            "result": "PASS" if passed else "FAIL",
            "last_line": last,
            "output": lines,
        })

    passed_count = sum(1 for r in results if r["result"] == "PASS")
    overall = "PASS" if results and passed_count == len(results) else "FAIL"

    if real_run:
        files = {}
        for name in CHECKED_FILES:
            path = out_dir / name
            files[name] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        handoff = {
            "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "checked_folder": "proving-ground/output",
            "files": files,
            "checks": results,
            "checks_run": len(results),
            "checks_passed": passed_count,
            "result": overall,
        }
        (out_dir / RESULTS_NAME).write_text(json.dumps(handoff, indent=2) + "\n", encoding="utf-8")
        print(f"--- wrote proving-ground/output/{RESULTS_NAME}")
    else:
        print(f"--- not the real output folder, {RESULTS_NAME} not written")

    if not results:
        print("checker: no checks found in proving-ground/checks, run stopped FAIL")
        return 1
    if overall == "FAIL":
        print(f"checker: {passed_count} of {len(results)} checks passed, run stopped FAIL")
        return 1
    print(f"checker: {passed_count} of {len(results)} checks passed PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
