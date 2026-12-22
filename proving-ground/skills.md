# Skills

Five Skills in `.claude/skills/`, each with a name and a description. Every one is used by the project.
`topic-interview` is not one of the five.

| Skill | What it does | Who uses it | Proof |
|---|---|---|---|
| plan-keeper | Runs milestones, issues and the plan log in GitHub | me | `proving-ground/pm/plan-log.md` (what it created and when) |
| safety-rules | Holds the eight safety rules for the checkout and how to give one PASS or FAIL verdict per rule | Security Reviewer; check 1, check 2 and the Page Maker read its `rules.json` | `proving-ground/output/review.json` |
| run-crew | Runs the four roles once, in order, and stops at the first step that fails | the scheduled run, and me | `proving-ground/runs/scheduled-check-results.json` and the run's commit `47b0a05` (8 December, 18:42) |
| status-writer | Writes `proving-ground/status.md` from the Checker's results and stops the run on a FAIL | the scheduled run | `proving-ground/status.md`, written in that same run |
| drive-sync | Gets the results into the owner's Google Drive, by the connector or by a hand upload | me | `proving-ground/proof/drive-proving-ground-results.png` |

## How each Skill was really used

- **safety-rules** is the one that was used by name. The Security Reviewer's verdicts in
  `proving-ground/output/review.json` are given against its `rules.json`, and both checks read that
  file too.
- **run-crew and status-writer** were used in the scheduled run of 8 December. That session was opened
  in `C:\Users\kseem\.claude`, not in the repository, so the Skills and the subagents were not
  registered in it. The session read the two Skill files and the role files and followed them, running
  each role as an agent told to follow its role file. So the run followed the Skills' steps, but it
  did not call them by name.
- **drive-sync** was used by its hand-upload route, because the Drive connector in my session was
  linked to a work account, not my school account. `proving-ground/connectors.md` says so.

## State of safety-rules

The Skill in `.claude/skills/safety-rules/` is the checkout version, with eight rules. Its proof is
`proving-ground/output/review.json` from the crew run of 4 December on the checkout scope: eight
verdicts, one per rule, 7 PASS and 1 FAIL (R3). Check 1 counted them against `rules.json`; its
output is in `proving-ground/runs/check1_pass.txt`.
