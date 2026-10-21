# Part 3: prediction

Written Wed 21 Oct 2026, about 5:35 pm, before any of the chain exists. Nothing in `project-01/chain/` other than this file, and no workflow for it, has been written yet.

## What the chain will do

A request file pushed to `project_01` triggers a GitHub Actions workflow. The workflow installs a Python static scanner (Bandit), runs it over `project-01/source/app.py`, writes the findings to `project-01/chain/out/report.md`, and commits that report back to the branch. Then I pull the branch and read the report. Two systems: my machine and GitHub on one side, GitHub Actions on the other, with the handoff crossed twice.

## Where I expect it to fail

**The step that runs the scanner.** Bandit signals "I found issues" with a non-zero exit code, the same signal a shell step uses for "I crashed". If the frozen `app.py` has even one thing Bandit flags, the step will exit non-zero, the workflow will stop before the report is written and committed, and the run will show red with nothing on the branch to read.

**Why that step and not another.** The commit-back pattern already worked once in module 3 with the same `permissions: contents: write` line and the same pull-then-push, so the GitHub side of the crossing is the part I trust most. The scanner is the new piece, and its idea of success is not the workflow's idea of success. That is the kind of seam this unit keeps pointing at: each system reports its own step honestly, and the report means something different on each side.

**The quieter version, if I guard the exit code.** If I make the step ignore Bandit's exit code so the report always lands, the opposite failure becomes possible: Bandit finds nothing, or is not actually run, and an empty report is committed green. I will not be able to tell "scanned, clean" from "did not scan" unless the report says how many lines were scanned.

## What I am not predicting

Not the push from my machine, which failed once in module 3 and then went through unchanged. Not the trigger filters, which I predicted wrongly last time. Not a permissions failure on the token, because the module 3 workflow proves the setting allows it.
