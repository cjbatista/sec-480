#!/usr/bin/env python3
"""Check 1: the review dropped nothing and is about the code that is really there.

Read-only. Prints one line per test and a last line ending PASS or FAIL. Exits 0 or 1.

Usage:  python proving-ground/checks/check1_review_complete.py [output_dir]

output_dir defaults to proving-ground/output. Point it at a broken copy to watch it fail.
It never prints code, review text or card data, only rule IDs, counts and line numbers.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RULES = REPO / ".claude" / "skills" / "safety-rules" / "rules.json"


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

    for path in (RULES, code_path, review_path):
        if not path.is_file():
            print(f"bad  missing file: {path.name}")
            print("check1 review-complete: a file is missing FAIL")
            return 1

    try:
        rule_ids = [r["id"] for r in json.loads(RULES.read_text(encoding="utf-8"))["rules"]]
        review = json.loads(review_path.read_text(encoding="utf-8"))
        verdicts = review["verdicts"]
        seen = [v["rule"] for v in verdicts]
    except (ValueError, KeyError, TypeError):
        print("bad  review.json or rules.json cannot be read as expected")
        print("check1 review-complete: unreadable handoff FAIL")
        return 1

    code = code_path.read_bytes()
    real_hash = hashlib.sha256(code).hexdigest()
    real_lines = len(code.splitlines())

    test(review.get("sha256") == real_hash, "review hash matches checkout.js")
    test(len(seen) == len(rule_ids), f"verdict count {len(seen)} against rule count {len(rule_ids)}")
    missing = [r for r in rule_ids if r not in seen]
    extra = [r for r in seen if r not in rule_ids]
    doubled = sorted({r for r in seen if seen.count(r) > 1})
    test(not missing, "no rule dropped" + (f" (missing: {', '.join(missing)})" if missing else ""))
    test(not extra, "no rule invented" + (f" (extra: {', '.join(map(str, extra))})" if extra else ""))
    test(not doubled, "no rule judged twice" + (f" (twice: {', '.join(map(str, doubled))})" if doubled else ""))

    for v in verdicts:
        rule = v.get("rule")
        lines = v.get("lines")
        word = v.get("verdict")
        test(word in ("PASS", "FAIL"), f"{rule} verdict is PASS or FAIL")
        lines_ok = isinstance(lines, list) and all(
            isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= real_lines for n in lines
        )
        test(lines_ok, f"{rule} line numbers exist in the code (1 to {real_lines})")
        if word == "FAIL":
            test(bool(lines), f"{rule} FAIL names at least one line")
        plain = v.get("plain")
        test(isinstance(plain, str) and bool(plain.strip()), f"{rule} has a plain-words sentence")

    if problems:
        print(f"check1 review-complete: {problems} problem(s) FAIL")
        return 1
    print(f"check1 review-complete: {len(rule_ids)} rules, {len(seen)} verdicts, hash matches PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
