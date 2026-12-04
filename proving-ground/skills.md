# Skills

Two of the five Skills exist so far.

| Skill | What it does | Who uses it | Proof |
|---|---|---|---|
| plan-keeper | Runs milestones, issues and the plan log in GitHub | me | proving-ground/pm/plan-log.md |
| safety-rules | Holds the safety rules for the checkout (what happens to the payment information: what gets tracked, where it gets sent, whether it is stored, whether it is exposed) and how to give one verdict per rule | Security Reviewer; check 1 and the Page Maker read its `rules.json` | none for the new scope yet, see below |

## State of safety-rules on 4 December

The scope changed on 4 December from a wishlist click feature to the checkout. The checkout
version of safety-rules, with eight rules, is written but staged in
`proving-ground/staging/dot-claude/skills/safety-rules/`. The Skill in
`.claude/skills/safety-rules/` is still the old six-rule wishlist version until the staged files
are moved into place.

The only proof so far, `proving-ground/output/review.json`, is from the old wishlist run and uses
the old six rules. The crew has not been rerun on the new scope, so there is no review against
the checkout rules yet.
