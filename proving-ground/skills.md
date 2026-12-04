# Skills

Two of the five Skills exist so far.

| Skill | What it does | Who uses it | Proof |
|---|---|---|---|
| plan-keeper | Runs milestones, issues and the plan log in GitHub | me | proving-ground/pm/plan-log.md |
| safety-rules | Holds the safety rules for the checkout (what happens to the payment information: what gets tracked, where it gets sent, whether it is stored, whether it is exposed) and how to give one verdict per rule | Security Reviewer; check 1 and the Page Maker read its `rules.json` | proving-ground/output/review.json |

## State of safety-rules on 4 December

The Skill in `.claude/skills/safety-rules/` is the checkout version, with eight rules. Its proof is
`proving-ground/output/review.json` from the crew run of 4 December on the checkout scope: eight
verdicts, one per rule, 7 PASS and 1 FAIL (R3). Check 1 counted them against `rules.json`; its
output is in `proving-ground/runs/check1_pass.txt`.
