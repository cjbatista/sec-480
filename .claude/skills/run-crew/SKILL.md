---
name: run-crew
description: Runs the Proving Ground crew once, in order (Builder, Security Reviewer, Checker, Page Maker), stopping at the first step that fails. Use when asked to run the crew, rebuild the checkout store, or when the scheduled run or the video needs a fresh crew run.
---

# Run the crew

Runs the four roles in `proving-ground/crew.md` once, each one reading the hand-off of the one
before. Only the fake visitors in `proving-ground/input/visitors.json` are used. Nothing is sent
to any real payment provider, and no address or phone number in that file is ever contacted.

## Steps

Run them one after another, never side by side. Stop at the first step that fails and report it.
Never write a file in `proving-ground/output/` yourself and never fix what a role hands off.

1. Delete the old hand-offs so every file is written by this run:
   `rm -f proving-ground/output/checkout.js proving-ground/output/review.json proving-ground/output/check-results.json proving-ground/output/page.html`
2. Builder: start the `builder` subagent by name, with only this instruction:
   "Do your job as your role file says."
3. Security Reviewer: start the `security-reviewer` subagent by name, with the same instruction.
   A FAIL verdict on a rule is a finding, not a failed step. Carry on.
4. Checker: run `python proving-ground/crew/run_checks.py` and show its output. If it exits 1 or
   its last line ends FAIL, stop here. Do not start the Page Maker.
5. Page Maker: start the `page-maker` subagent by name, with the same instruction.
6. List `proving-ground/output/` and say how long the run took.

Name each role as it starts, so a person watching knows who is working.

## What this never does

Open the page, run the checkout code, call any address named in it, or touch any file outside
`proving-ground/output/`.
