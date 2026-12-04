# Crew

Four roles, the four on the scope card. Each one reads the hand-off of the one before it.

| Role | Its one job | Built as | Reads | Hands off |
|---|---|---|---|---|
| Builder | Writes the wishlist click feature from the owner's prompt | Subagent role file `proving-ground/crew/builder.md`, with `name` and `description`. Not yet registered in `.claude/agents/` (see below). | `proving-ground/input/prompt.md` | `proving-ground/output/click-feature.js` |
| Security Reviewer | Reads that code for risky patterns and gives one PASS or FAIL verdict per safety rule | Subagent role file `proving-ground/crew/security-reviewer.md`, with `name` and `description`, using the safety-rules Skill's `rules.json`. Not yet registered in `.claude/agents/` (see below). | `proving-ground/output/click-feature.js` | `proving-ground/output/review.json` |
| Checker (quality control) | Runs every check in `proving-ground/checks/` and stops the run on a FAIL | Script `proving-ground/crew/run_checks.py` | `proving-ground/output/review.json`, with the code file it names, through the checks | `proving-ground/output/check-results.json` |
| Page Maker | Builds the demo product page that shows the results in plain words | Subagent role file `proving-ground/crew/page-maker.md`, with `name` and `description`. Not yet registered in `.claude/agents/` (see below). | `proving-ground/output/check-results.json`, with the review and code file it names | `proving-ground/output/page.html` |

## The three subagents are not registered yet

The three role files are written as subagent files, with `name`, `description` and `tools` at the
top, but they sit in `proving-ground/crew/`. The Claude sessions that built them were not allowed to
write anything under `.claude/`, so the owner has to move them, from the repository root:

```
git mv proving-ground/crew/builder.md .claude/agents/builder.md
git mv proving-ground/crew/security-reviewer.md .claude/agents/security-reviewer.md
git mv proving-ground/crew/page-maker.md .claude/agents/page-maker.md
```

Until then each one is run by a general-purpose subagent told to read the role file and follow
it exactly. That means the `tools` and `skills` lines are instructions the subagent reads, not
limits the session enforces. After the move, the "Built as" cells above and step 2 below need the
new paths.

## How to run the crew

You need Claude Code and Python 3. Nothing else to install. Clone the repository, open Claude Code
at the repository root, and give it this prompt:

```
Run the Proving Ground crew once, in this order. Stop at the first step that fails and report it.
Do not write any file in proving-ground/output/ yourself and do not fix anything a role hands off.

1. Delete the old hand-offs so every file is written by this run:
   rm -f proving-ground/output/click-feature.js proving-ground/output/review.json proving-ground/output/check-results.json proving-ground/output/page.html
2. Builder: start a subagent with only this instruction:
   "Read proving-ground/crew/builder.md and follow it exactly."
3. Security Reviewer: start a new subagent with only this instruction:
   "Read proving-ground/crew/security-reviewer.md and follow it exactly."
4. Checker: run  python proving-ground/crew/run_checks.py  and show its output.
   If it exits 1 or its last line ends FAIL, stop here. Do not start the Page Maker.
5. Page Maker: start a new subagent with only this instruction:
   "Read proving-ground/crew/page-maker.md and follow it exactly."
6. List proving-ground/output/ and say how long the run took.
```

The steps run one after another, never side by side, because each role reads the hand-off before
it. Then open `proving-ground/output/page.html` in a browser to see the page.

## The Checker

`python proving-ground/crew/run_checks.py` runs every `check*.py` in `proving-ground/checks/` in
name order, so a new check is picked up without changing the script. A check passes only if it
exits 0 and its last line ends `PASS`. No checks found counts as `FAIL`. The script prints each
check's own output, writes `check-results.json`, and exits 1 on any `FAIL`, which is where the run
stops.

Given another folder, `python proving-ground/crew/run_checks.py proving-ground/runs/broken`, it
runs the same checks there and writes nothing, so the broken copy stays as it was.

## Check 1

`python proving-ground/checks/check1_review_complete.py [output_dir]` only reads. It tests that the
review has exactly one verdict per rule in `.claude/skills/safety-rules/rules.json`, that the hash
in the review matches the code file, and that every line number named exists in the code.

The broken copy in `proving-ground/runs/broken/` is the 3 December output with one change: the R6
verdict was removed from `review.json`, as if the reviewer had dropped a finding at the handoff.
`proving-ground/runs/check1_fail.txt` is the check's output on that copy.

## What the verdicts mean

Two different things say PASS or FAIL. The Security Reviewer gives a verdict per rule, and a rule
can be a FAIL: that is a finding, and the page shows it. The Checker's checks test that the
hand-offs are whole and match each other, and a FAIL there stops the run.

The rules are inspired by SOC 2 ideas. A PASS on a rule, on all six, or on every check does not
prove the code is safe and does not make it SOC 2 compliant.
