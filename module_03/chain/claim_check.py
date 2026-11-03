"""Check a claim table against the evidence it quotes.

Reads a request file naming a markdown claim table and an evidence folder, then checks every row:
  * `type` is exactly one of stated, inferred, unsupported
  * `NO EVIDENCE` appears only on a row typed unsupported
  * every backtick-quoted span in the evidence cell is found verbatim in the evidence files
Writes a markdown report. Exits non-zero only when the chain itself failed (missing files, no rows
parsed), not when claims fail, so a failing table still produces a report.
"""
import os
import sys

TYPES = {"stated", "inferred", "unsupported"}
SHORT = 8  # a quoted span shorter than this matches too easily to prove anything


def read_request(path):
    req = {}
    for line in open(path, encoding="utf-8"):
        if ":" in line and not line.lstrip().startswith("#"):
            key, value = line.split(":", 1)
            req[key.strip().lower()] = value.strip()
    return req


def split_row(line):
    """Split a markdown table row on pipes that are not inside backticks or escaped."""
    cells, cur, in_code, i = [], "", False, 0
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur.strip())
    return cells


def find_table(text):
    """Return (header, rows) for the first table whose header names id, claim, evidence and type."""
    lines = text.splitlines()
    for n, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        header = [c.lower() for c in split_row(line)]
        if {"id", "claim", "evidence", "type"} <= set(header):
            rows = []
            for row in lines[n + 1:]:
                if not row.strip().startswith("|"):
                    break
                cells = split_row(row)
                if all(set(c) <= set("-: ") for c in cells):
                    continue  # the separator row
                rows.append(dict(zip(header, cells)))
            return header, rows
    return None, []


def quoted_spans(cell):
    parts = cell.split("`")
    return [parts[i] for i in range(1, len(parts), 2) if parts[i]]


def main(request_path, report_path, run_id, sha):
    req = read_request(request_path)
    table_path, evidence_dir = req.get("table", ""), req.get("evidence", "")
    problems = []
    if not os.path.isfile(table_path):
        problems.append(f"table not found: `{table_path}`")
    if not os.path.isdir(evidence_dir):
        problems.append(f"evidence folder not found: `{evidence_dir}`")

    files, corpus = [], ""
    if not problems:
        for root, _, names in os.walk(evidence_dir):
            for name in sorted(names):
                p = os.path.join(root, name)
                text = open(p, encoding="utf-8", errors="replace").read()
                files.append((p, text.count("\n")))
                corpus += text + "\n"
        header, rows = find_table(open(table_path, encoding="utf-8").read())
        if header is None:
            problems.append("no table with id, claim, evidence and type columns")
        elif not rows:
            problems.append("table header found but no rows parsed")
    else:
        header, rows = None, []

    results = []
    for row in rows:
        rid, rtype, ev = row.get("id", "?"), row.get("type", ""), row.get("evidence", "")
        reasons, checked = [], 0
        if rtype not in TYPES:
            reasons.append(f"type `{rtype}` is not stated, inferred or unsupported")
        if ev.strip() == "NO EVIDENCE":
            if rtype != "unsupported":
                reasons.append("NO EVIDENCE on a row not typed unsupported")
        else:
            spans = quoted_spans(ev)
            long_spans = [s for s in spans if len(s) >= SHORT]
            if not long_spans:
                reasons.append("no quotation long enough to check" if spans else "no quotation in the cell")
            for s in long_spans:
                checked += 1
                if s not in corpus:
                    near = " ".join(s.split()) in " ".join(corpus.split())
                    reasons.append(f"not found verbatim{' (matches only if whitespace is ignored)' if near else ''}: `{s[:60]}`")
        results.append((rid, rtype, checked, "PASS" if not reasons else "FAIL", "; ".join(reasons)))

    passed = sum(1 for r in results if r[3] == "PASS")
    status = "CHAIN FAILED" if problems else ("ALL ROWS PASS" if passed == len(results) else "SOME ROWS FAIL")
    out = [
        "# Claim check report",
        "",
        f"- **Status:** {status}",
        f"- **Table:** `{table_path}`",
        f"- **Evidence:** `{evidence_dir}`, {len(files)} files: " + ", ".join(f"`{os.path.basename(p)}` ({n} lines)" for p, n in files),
        f"- **Rows parsed:** {len(results)}. **Pass:** {passed}. **Fail:** {len(results) - passed}",
        f"- **Run:** {run_id}, commit `{sha}`",
        "",
    ]
    out += [f"- **Chain problem:** {p}" for p in problems]
    if results:
        out += ["| id | type | quotes checked | result | reason |", "|---|---|---|---|---|"]
        out += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4].replace('|', '&#124;')} |" for r in results]
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    open(report_path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
