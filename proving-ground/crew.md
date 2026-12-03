# Crew

Two of the four roles on the scope card exist so far.

| Role | Its one job | Built as | Reads | Hands off |
|---|---|---|---|---|
| Builder | Writes the wishlist click feature from the owner's prompt | Role file at `proving-ground/crew/builder.md`. Run in the 3 December session by a general-purpose subagent told to follow that file. Not yet a registered subagent: that session could not write to `.claude/agents/`, and the owner still has to copy the file there. | `proving-ground/input/prompt.md` | `proving-ground/output/click-feature.js` |
| Security Reviewer | Reads that code for risky patterns and gives one PASS or FAIL verdict per safety rule | Role file at `proving-ground/crew/security-reviewer.md`, using the safety-rules Skill's `rules.json`. Run in the 3 December session by a general-purpose subagent told to follow that file. Not yet a registered subagent: that session could not write to `.claude/agents/`, and the owner still has to copy the file there. | `proving-ground/output/click-feature.js` | `proving-ground/output/review.json` |

## Not built yet

- **Checker** (runs the pass/fail checks and stops the run on a FAIL).
- **Page Maker** (builds the demo page showing the results).

## How the roles were run

`builder` and `security-reviewer` were not loaded by name. Each run was a general-purpose subagent
given one instruction: read the role file and follow it exactly. Because of that, the `tools` and
`skills` lines in each role file were instructions the subagent read, not limits the session
enforced.

## Check 1

`python proving-ground/checks/check1_review_complete.py [output_dir]` only reads. It tests that the
review has exactly one verdict per rule in `.claude/skills/safety-rules/rules.json`, that the hash
in the review matches the code file, and that every line number named exists in the code.

The broken copy in `proving-ground/runs/broken/` is the real output with one change: the R6 verdict
was removed from `review.json`, as if the reviewer had dropped a finding at the handoff.
`proving-ground/runs/check1_fail.txt` is the check's output on that copy.

## What the verdicts mean

The rules are inspired by SOC 2 ideas. A PASS on a rule, or on all six, does not prove the code is
safe and does not make it SOC 2 compliant.
