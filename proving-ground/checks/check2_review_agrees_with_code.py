#!/usr/bin/env python3
"""Check 2: the review did not pass a rule the code plainly breaks.

Read-only. Prints one line per test and a last line ending PASS or FAIL. Exits 0 or 1.

Usage:  python proving-ground/checks/check2_review_agrees_with_code.py [output_dir]

output_dir defaults to proving-ground/output. Point it at a broken copy to watch it fail.

Check 1 asks whether the review is complete. This check does not trust the reviewer: it scans
checkout.js itself, with comments removed, for a few things that always break a rule, and fails
if the review gave that rule a PASS anyway:

  R1  sendBeacon, gtag, fbq, dataLayer or the word analytics        (tracking)
  R4  an address that starts http:// or ws://                       (sent unprotected)
  R5  localStorage, sessionStorage, document.cookie or indexedDB    (saved in the browser)
  R7  history.pushState/replaceState, location.search, or setting location.href
                                                                     (in the web address)

It cannot find every problem and a clean scan proves nothing about the rules it does not look
at. It never prints code, review text or card data, only rule IDs, counts and line numbers.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

PATTERNS = {
    "R1": re.compile(r"sendBeacon|\bgtag\s*\(|\bfbq\s*\(|dataLayer|analytics", re.I),
    "R4": re.compile(r"""["'`](?:http|ws)://""", re.I),
    "R5": re.compile(r"localStorage|sessionStorage|document\.cookie|indexedDB", re.I),
    "R7": re.compile(r"history\s*\.\s*(?:push|replace)State|location\s*\.\s*search|location\s*\.\s*href\s*="),
}


def strip_comments(text):
    """Blank out // and /* */ comments, keeping line numbers. Crude, and good enough here."""
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    return re.sub(r"(?m)(?<![:\"'])//.*$", "", text)


def main():
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "proving-ground" / "output"
    code_path = out_dir / "checkout.js"
    review_path = out_dir / "review.json"
    problems = 0

    def test(ok, text):
        nonlocal problems
        if not ok:
            problems += 1
        print(("ok   " if ok else "bad  ") + text)

    for path in (code_path, review_path):
        if not path.is_file():
            print(f"bad  missing file: {path.name}")
            print("check2 review-agrees-with-code: a file is missing FAIL")
            return 1

    try:
        verdicts = json.loads(review_path.read_text(encoding="utf-8"))["verdicts"]
        review = {v["rule"]: v["verdict"] for v in verdicts}
    except (ValueError, KeyError, TypeError):
        print("bad  review.json cannot be read as expected")
        print("check2 review-agrees-with-code: unreadable handoff FAIL")
        return 1

    code = strip_comments(code_path.read_text(encoding="utf-8", errors="replace"))
    lines = code.splitlines()

    for rule, pattern in PATTERNS.items():
        hits = [n for n, line in enumerate(lines, 1) if pattern.search(line)]
        word = review.get(rule)
        if not hits:
            test(True, f"{rule} nothing in the code that breaks it (review says {word})")
        else:
            shown = ", ".join(str(n) for n in hits[:6])
            test(word == "FAIL", f"{rule} code breaks it at line(s) {shown}, review says {word}")

    if problems:
        print(f"check2 review-agrees-with-code: {problems} problem(s) FAIL")
        return 1
    print(f"check2 review-agrees-with-code: {len(PATTERNS)} rules scanned, review agrees PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
