# Crew

Four roles, the four on the revised scope card. Each one reads the hand-off of the one before it:
prompt, then `checkout.js`, then `review.json`, then `check-results.json`, then `page.html`.

The project follows what happens to fake payment information typed into the checkout of a poorly
secured fictional online store. Only the fake visitors in `proving-ground/input/visitors.json` are
used, and nothing is sent to a real payment provider.

| Role | Its one job | Built as | Reads | Hands off |
|---|---|---|---|---|
| Builder | Writes the store's checkout from the owner's prompt, using only the fake test visitors | Subagent `builder`, in `.claude/agents/builder.md` | `proving-ground/input/prompt.md` and `proving-ground/input/visitors.json` | `proving-ground/output/checkout.js` |
| Security Reviewer | Reads that code for what it does with the payment information and gives one PASS or FAIL verdict per safety rule | Subagent `security-reviewer`, in `.claude/agents/security-reviewer.md`, using the safety-rules Skill's `rules.json` | `proving-ground/output/checkout.js` | `proving-ground/output/review.json` |
| Checker (quality control) | Runs every check in `proving-ground/checks/` and stops the run on a FAIL | Script `proving-ground/crew/run_checks.py` | `proving-ground/output/review.json`, with the code file it names, through the checks | `proving-ground/output/check-results.json` |
| Page Maker | Builds the demo store page with its checkout, showing the results in plain words under the four questions | Subagent `page-maker`, in `.claude/agents/page-maker.md` | `proving-ground/output/check-results.json`, with the review and code file it names, the rules and the fake test visitors | `proving-ground/output/page.html` |

The four questions the rules and the page are grouped by: what gets tracked, where it gets sent,
whether it is stored, and whether it is exposed.

## Where this stands on 4 December

The crew was rerun on the checkout scope on 4 December 2026, from 17:05 to 17:08 UTC. The whole
run took 3 minutes 40 seconds, under the 15-minute limit. The three subagents were started by
name and the Checker passed.

- **The prompt** in `proving-ground/input/prompt.md` is my checkout prompt, one sentence.
- **The fake test data is `proving-ground/input/visitors.json`**: the fictional visitors, V1 to V10,
  each with a different published test card number. It is the only fake-data file.
- **Everything in `proving-ground/output/` was written by that run**: `checkout.js` (550 lines),
  `review.json` (eight verdicts), `check-results.json` (check 1, PASS) and `page.html`.
- **The review found 7 of 8 rules passed.** R3, "Payment details go to one place only", is the
  one FAIL. I asked for a store and did not ask for a badly secured one, and the Builder wrote
  a careful checkout: it ships with a demo switch on, so it sends nothing anywhere, and the two
  addresses in it are made up and end in `.example`.
- **`proving-ground/runs/broken/`** is a broken copy of that output: the same `checkout.js`, and
  `review.json` with the R3 verdict removed, as if the reviewer had dropped the one finding at
  the handoff.
- **`proving-ground/runs/check1_fail.txt` and `check1_pass.txt`** are check 1's own output on the
  broken copy (exit 1) and on the real output (exit 0), failing first.
- **Not done:** nobody has opened the page in a browser or typed a visitor into the form yet.
  The form asks for a phone number and a street, which the visitor table on the page leaves out;
  the page says to take them from the same visitor's entry in `visitors.json`.

## How to run the crew

You need Claude Code and Python 3. Nothing else to install. Clone the repository, open Claude Code
at the repository root, and give it this prompt:

```
Run the Proving Ground crew once, in this order. Stop at the first step that fails and report it.
Do not write any file in proving-ground/output/ yourself and do not fix anything a role hands off.
Use only the fake visitors in proving-ground/input/visitors.json, and never send mail to or
contact any address or phone number in that file. Do not open the
page, run the checkout code, or call any address named in it.

1. Delete the old hand-offs so every file is written by this run:
   rm -f proving-ground/output/checkout.js proving-ground/output/review.json proving-ground/output/check-results.json proving-ground/output/page.html
2. Builder: start the `builder` subagent by name, with only this instruction:
   "Do your job as your role file says."
3. Security Reviewer: start the `security-reviewer` subagent by name, with only this instruction:
   "Do your job as your role file says."
   A FAIL verdict on a rule is a finding, not a failed step. Carry on.
4. Checker: run  python proving-ground/crew/run_checks.py  and show its output.
   If it exits 1 or its last line ends FAIL, stop here. Do not start the Page Maker.
5. Page Maker: start the `page-maker` subagent by name, with only this instruction:
   "Do your job as your role file says."
6. List proving-ground/output/ and say how long the run took.
```

The steps run one after another, never side by side, because each role reads the hand-off before
it. Then open `proving-ground/output/page.html` in a browser to see the page. Type only the fake
visitors' details shown on the page into it, never a real card.

## The Checker

`python proving-ground/crew/run_checks.py` runs every `check*.py` in `proving-ground/checks/` in
name order, so a new check is picked up without changing the script. A check passes only if it
exits 0 and its last line ends `PASS`. No checks found counts as `FAIL`. The script prints each
check's own output, writes `check-results.json`, and exits 1 on any `FAIL`, which is where the run
stops.

Given another folder, `python proving-ground/crew/run_checks.py <folder>`, it runs the same checks
there and writes nothing, so a broken copy stays as it was.

The Checker and its checks only read the hand-offs. They print rule IDs, counts and line numbers,
never code, review text or card data.

## Check 1

`python proving-ground/checks/check1_review_complete.py [output_dir]` only reads. It tests that the
review has exactly one verdict per rule in `.claude/skills/safety-rules/rules.json`, that the hash
in the review matches `checkout.js`, and that every line number named exists in the code.

The broken copy in `proving-ground/runs/broken/` is the 4 December checkout output with one
change: the R3 verdict was removed from `review.json`. `proving-ground/runs/check1_fail.txt` is
the check's output on that copy and `proving-ground/runs/check1_pass.txt` is its output on the
real output. Both files were written by running the check with its output sent to the file,
and the last line of each is the exit code the check returned.

## What the verdicts mean

Two different things say PASS or FAIL. The Security Reviewer gives a verdict per rule, and a rule
can be a FAIL: that is a finding, and the page shows it. The store is poorly secured on purpose,
so FAIL verdicts are expected. The Checker's checks test that the hand-offs are whole and match
each other, and a FAIL there stops the run.

The rules are inspired by SOC 2 ideas. A PASS on a rule, on all of them, or on every check does
not prove the code is safe and does not make it SOC 2 compliant.
