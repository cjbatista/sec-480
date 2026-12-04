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

The scope changed on 4 December from a wishlist click feature to the checkout. The crew has not
been rerun on the new scope yet.

- **Everything in `proving-ground/output/` is from the old wishlist run of 4 December**:
  `click-feature.js`, `review.json`, `check-results.json` and `page.html`. None of it is about a
  checkout. It stays as it is until the real rerun replaces it.
- **`proving-ground/runs/broken/` and `proving-ground/runs/check1_fail.txt` are also from the old
  scope** (the 3 December wishlist output with the R6 verdict removed, and check 1's output on it).
- **`proving-ground/input/prompt.md` is still the old wishlist prompt.** I write the checkout
  prompt myself and it is not in yet.
- **The subagent files and the safety rules are for the checkout.** The three files in
  `.claude/agents/` and the safety-rules Skill, with eight rules, are in place.
- **The fake test data is `proving-ground/input/visitors.json`**: the fictional visitors, V1 to V10,
  each with a different published test card number. It is the only fake-data file.
- **Check 1 and `run_checks.py` already look for `checkout.js`.** Run on the old output or on the
  old broken copy today, check 1 stops at `missing file: checkout.js`. That is expected and is
  not the failing-check evidence: new evidence comes from the rerun.

## How to run the crew

Not yet: this needs the checkout prompt first.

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

The first rerun also has to remove the old `proving-ground/output/click-feature.js` once, since
step 1 no longer names it.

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

The broken copy in `proving-ground/runs/broken/` and `proving-ground/runs/check1_fail.txt` are
from the old scope, as said above. A new broken copy and a new failing output will be made from
the rerun's real output, by running the check, not by typing.

## What the verdicts mean

Two different things say PASS or FAIL. The Security Reviewer gives a verdict per rule, and a rule
can be a FAIL: that is a finding, and the page shows it. The store is poorly secured on purpose,
so FAIL verdicts are expected. The Checker's checks test that the hand-offs are whole and match
each other, and a FAIL there stops the run.

The rules are inspired by SOC 2 ideas. A PASS on a rule, on all of them, or on every check does
not prove the code is safe and does not make it SOC 2 compliant.
