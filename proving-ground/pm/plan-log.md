# Plan log

## 2026-11-30 — Initial Act 2 plan

Created milestones #4 `Dec 4 Check-in` (due Dec 4, 2026) and #5 `Final Project Completion` (due Dec 8, 2026), and labels `final-plan`, `final-build`, and `final-submit`.

Created issues #78–#80 for the Dec 4 check-in and #81–#87 for final-project completion. All ten issues are assigned to `cjbatista`, carry the `Final_Project` label plus a workstream label, have a milestone, and end with `Made by the plan-keeper skill`.

Act 3 remains gated on issue #77 saying approved.

## 2026-11-30 — Board created

Created the private `SEC 480 Final Project` board (#2), linked it to `cjbatista/sec-480`, and verified its status options: Todo, In Progress, Done. Enabled Auto-add for repository `sec-480` with the `is:issue` filter. Added issues #76–#87; the board now contains twelve items.

## 2026-12-03 — Issue #80 closed

Pull request #90 merged the Dec 4 check-in pieces into `final` (merge commit `6632978`): the safety-rules Skill, the Builder and Security Reviewer role files with their run output, and check 1 with its failing run in `proving-ground/runs/check1_fail.txt`.

Checked #80's acceptance criteria against the files on `final`, then closed #80 as completed. The two roles are role files in `proving-ground/crew/`, not registered subagents yet; that work stays under #82.

## 2026-12-04 — PR #93 merged, #82 still open, scope changed to the checkout

Pull request #93 merged into `final` with a merge commit (`a1b568d`). It brought the four-role crew: the `builder`, `security-reviewer` and `page-maker` subagents in `.claude/agents/`, the Checker script `proving-ground/crew/run_checks.py`, and the 4 December run output in `proving-ground/output/`.

Issue #82 (define the four-role crew, including at least two subagents) is still open after the merge. Nothing closed it and it was not changed. Its acceptance criteria were written for the crew that #93 merged, and that crew now has to be redone for the new scope, so #82 stays open until the crew is rerun and its criteria are checked against the files.

The scope changed. I discussed it with Joe in person on 4 December and he approved it in person: the project now follows what happens to fake payment information entered at the checkout of a poorly secured fictional online store, instead of the wishlist click feature. The revised scope card is a comment on #77: https://github.com/cjbatista/sec-480/issues/77#issuecomment-7417958184. The approval was given in person and is not recorded on GitHub by Joe.

No issues, milestones or labels were created, changed or closed for this entry. #83 (two checks) and #81 (five Skills) are related to the rework but are not finished by it.

## 2026-12-04 — Crew rerun on the checkout scope, new check 1 evidence

The crew was rerun on the checkout scope with my prompt and the ten fake visitors in `proving-ground/input/visitors.json`. The `builder`, `security-reviewer` and `page-maker` subagents were started by name and the Checker passed. The run took 3 minutes 40 seconds. Its four hand-offs are in `proving-ground/output/` (commit `c08c936`). The review gave 7 PASS and 1 FAIL (R3).

Check 1 was seen failing first, then passing: `proving-ground/runs/check1_fail.txt` is its output on the broken copy in `proving-ground/runs/broken/` (the R3 verdict removed), and `proving-ground/runs/check1_pass.txt` is its output on the real output. The old wishlist output, broken copy and failing output were replaced.

No issues, milestones or labels were created, changed or closed. #82 (crew), #83 (two checks) and #81 (five Skills) stay open: check 2, three more Skills, the scheduled run and Google Drive are not done.

## 2026-12-08 — Issue #97 created for pull request #95

Created issue #97, "Keep the final-to-main pull request #95 open with the topic, roles and both check results" (https://github.com/cjbatista/sec-480/issues/97). It tracks the pull request from `final` into `main` that the brief asks for (CP14). Read back after creating: open, labels `Final_Project` and `final-submit`, assigned to `cjbatista`, milestone Final Project Completion, body ends with the plan-keeper line.

No labels or milestones were created and no other issue was changed or closed. Pull request #95 itself was not edited.
