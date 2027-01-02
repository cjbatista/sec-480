---
name: status-writer
description: Writes proving-ground/status.md from the Checker's check-results.json, one short report of what the last run found, and stops the run on a FAIL. Use at the end of the scheduled run, or whenever asked for the status of the last crew run.
---

# Write the status

Turns the Checker's hand-off into `proving-ground/status.md`, so a person can see in one place
whether the last run passed. It reports what the Checker found. It never judges the code itself
and never fixes anything.

## Steps

1. Read `proving-ground/output/check-results.json`. If it is missing, the status is `FAIL` and
   the reason is "the Checker wrote no results".
2. Write `proving-ground/status.md`, replacing the old one, with exactly these parts:
   - `# Status`
   - `Run at: <UTC time now, like 2026-12-08T22:30:00Z>`
   - `Result: PASS` or `Result: FAIL` on a line of its own, copied from the `result` field. Never
     soften it.
   - `Checks passed: <checks_passed> of <checks_run>`
   - One line per check: its file name and its PASS or FAIL.
   - One sentence for a shop owner saying what that means. A FAIL names which check failed and
     says nothing was fixed.
3. If the result is `FAIL`: say so in `status.md`, commit it, and stop. No fixing, no second try.

## What this never does

Print card numbers or any code, edit a hand-off file, or write anywhere except
`proving-ground/status.md`.
