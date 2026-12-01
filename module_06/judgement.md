# Act 4: judgement

Each criterion from `criteria.md`, judged against the repository as it stands after act 3 (`b0977dc` and `2b4af72`
on `module_06`), with the evidence beside it.

## The criteria

| # | Criterion, short | Met? | Evidence |
|---|---|---|---|
| 1 | Two clicks from `README.md` on `main` to any module's work | **Not met** | `git show origin/main:README.md` is still one line. The map is on `module_06` and reaches `main` only when this branch merges. On `module_06` the paths work: README to the branch tree link to the directory is two clicks |
| 2 | One row per module and project, no empty cell, states from a fixed list | Partly | Eight rows, no empty cells. Two cells hold "none" where the criterion did not allow it: Project 2's branch, because there is none, and module 1's PR, with the state "merged" for work that never had one. The list of states had no word for "on `main` without a pull request" |
| 3 | Every existing journal and survey linked; every missing one named | Met | Journals 01, 02 on `main`, 03 on `module_03`, each linked with its branch; 04, 05, 06 listed as missing by path. Survey `module-03.md` linked; `surveys/S02.md` listed as missing |
| 4 | Every root file and `status/` explained in one line | Met | Thirteen rows. I counted the root entries in `git ls-tree origin/main`: every one has a row, including `.github/workflows/status.yml` |
| 5 | No graded file moved | Met | `sessions/file-lists-before.txt` against the same listing afterwards: one line differs, `module_05/sessions/working.md`, which I added on `module_05`. Zero removals, zero renames |
| 6 | Every map row checked by command, and the check recorded | Met | `sessions/map-checks.md`: the worker's commands as reported, and my checks on its output, including the two that found errors |
| 7 | PR states match GitHub at the time of the commit, and the README says when | Met | Stamp "6:01 PM Eastern"; `gh pr list` rerun at 6:01 PM returned #34 open, #24 open, #10 merged; commit `b0977dc` at 18:01:21 |
| 8 | Each stub keeps its line and gains exactly one | Met | `git diff -U0` on the seven stubs: 7 insertions, 0 deletions |
| 9 | README under 80 lines | Met | `wc -l README.md`: 53 |

Six met, one partly, one not met. Two more things below that no criterion asked.

## Which criteria were the wrong things to have asked for

**Criterion 7 was easy to satisfy and measures nothing a reader needs.** It is true for the minute around the
commit. The moment #24 or #34 merges, the README is wrong and nothing in this module notices. I asked for a
snapshot to be accurate at the instant it was taken, which every snapshot is. What I should have asked for:
the README says how to get the current state (it does, by accident: the `gh pr list` command is in the first
paragraph) and the thing that already runs every morning, `status.yml`, writes the pull request list beside the
issue list so the map has a live companion. That criterion would have cost one line in a workflow and would
have stayed true. What made me see it: the worker warned the stamp would go stale before I had committed, and
the fix I applied, rerunning the check, is a fix that has to be applied again every day.

**Criterion 9 was a guard nothing pushed against.** 53 lines against a limit of 80. It was easy to meet and
improved nothing; a 90-line README with the same content would have been fine. Not harmful, not useful.

**Criterion 1 was written for a repository the lab does not let me produce.** It says "on `main`". The lab says
the pull request is a container nobody opens, and my own plan says this branch does not reach into others. So the
criterion can only be met by a merge that is not part of the module. On the branch it is met; on `main` it is
not; and I wrote it without noticing that the two are different places. What I would ask instead: "a stranger
starting at the README on the module's branch, or at the PR that holds it", which is where a grader actually
starts.

## What mattered that no criterion asked about

1. **That the map is not where the stranger starts.** Criterion 1 caught this by the accident of saying
   "`main`". Nothing asked whether the deliverable of a module about legibility would itself be findable.
2. **My own blast radius.** The worker edited files in the same clone I was committing module 5 from, and I
   switched branches under it once. No criterion asked about how the work would be done, only about what it
   would leave. `interventions.md` records it. The repository came out clean; the process was not.
3. **Whether the stubs will be read at all.** Change 2 added seven near-identical lines. I cannot judge from the
   repository whether anyone will land in `module_05/` on `main` and read line 2 rather than line 1. The
   criterion (8) checks the lines are there, not that they do anything, and I do not know how to write one that
   checks the second.

## The line I would write differently

Criterion 7. Instead of "matches GitHub at the time of the commit": "the repository holds something that updates
the pull request states without me, and the README says where it is."
