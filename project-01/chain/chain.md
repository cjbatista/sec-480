# Part 3: the chain

**Route:** my machine to GitHub, GitHub to Actions, Actions back to the branch, and the branch back to me.
**Prediction:** `prediction.md`, commit `9e71802` at 17:33:03 EDT on Wed 21 Oct 2026, before any of the chain existed.

## What it does

A request file pushed to `project_01` starts `.github/workflows/source-scan.yml`. The workflow installs Bandit, a
static scanner for Python, runs it over `project-01/source/`, writes the output to `project-01/chain/out/report.md`,
shows the same text on the run's summary page, and commits the report back to the branch as `github-actions[bot]`.
Then I pull and read it. It is the module 3 chain with the checker swapped for a scanner.

| Step | What happens | Request 1 (run `39679790956`) | Request 2 (run `39679882013`) |
|---|---|---|---|
| 1 | I push the workflow and `chain/request.txt` | `cb9161c`, landed 21:33:42Z | `5e3389e`, landed 21:34:22Z |
| 2 | The push starts the workflow | Started 21:33:45Z, 3 seconds after the push | Started 21:34:25Z, 3 seconds after |
| 3 | Actions checks out the branch and installs Bandit | Both steps green | Both steps green |
| 4 | Bandit scans `source/` and the report is written | **Failed**, 21:33:53Z. Bandit never ran | Green. `No issues identified`, 131 lines scanned |
| 5 | The report is committed back to `project_01` | Skipped | `2a4c6a1` by `github-actions[bot]`, 21:34:38Z |
| 6 | I pull and read the report | Nothing to pull | Pulled; the file matches the run summary |

Times are GitHub's, from `gh run view` and the commit log, not from anything the run wrote about itself.

## What broke, and where

**Request 1 failed at step 4, inside the step I predicted, for a reason I did not predict.** The step's log:

```
/home/runner/work/_temp/b92702fe-dc5f-4c83-a57a-1ccd863aa22c.sh: line 9: project-01/chain/out/report.md: No such file or directory
##[error]Process completed with exit code 1.
```

Line 9 of the step is the shell redirect into `project-01/chain/out/report.md`. I had made `project-01/chain/out/`
on my machine with `mkdir`, but git does not track an empty directory, so the directory was never committed and
did not exist on the runner. The shell failed on opening the output file before Bandit started. The step showed
red, the commit step was skipped, and nothing landed on the branch.

**The fix was one line**, `mkdir -p project-01/chain/out` at the top of the step, committed as `5e3389e` with a
second request. Request 2 ran clean end to end.

## Against the prediction

**The prediction named step 4**, the scanner, and said it would fail because Bandit reports findings with a non-zero
exit code, the same signal the shell reads as a crash, so a single flagged line in `app.py` would stop the step
before the report was written.

**Step 4 did fail on request 1, so the step was right. The reason was wrong.** Bandit did not get to run. What
failed was a plain shell redirect into a directory that existed on my machine and not on the runner. Nothing in
the prediction considered that the runner's checkout and my working tree differ, and that is exactly the kind
of gap a chain hides: both sides were right about their own state.

**On request 2 the predicted mechanism did not fire either, because Bandit found nothing.** It exited 0 and wrote
`No issues identified`. I checked the premise separately on my machine with Bandit 1.9.4: on a two-line file calling
`subprocess` with `shell=True` it reports two issues and exits 1; on the frozen `source/` it reports nothing and
exits 0, with the same 131-line count the runner reported. So the mechanism I predicted is real, and the workflow
as written would have gone red on any flagged line. The frozen source has none, so the failure I predicted had
nothing to fire on.

**What I got right** is the thing I called the quieter version: a green run with an empty findings list, where
"scanned, clean" and "did not scan" would look the same. That is the output I am holding. The line that tells
them apart is `Total lines of code: 131`, and it is there because Bandit prints it, not because I asked for it.

## Where a success message could not be trusted

- **A green run means the report landed, not that the code is clean.** Request 2 is green and the findings list is
  empty. The two facts are independent. If Bandit had found something, the step would have exited 1, the run
  would have gone red, and the report would still have been written to disk but never committed. Red would
  have meant "found something", which is backwards.
- **An empty findings list needs the line count beside it.** `No issues identified` on its own is what a scan of
  nothing would also say. `Total lines of code: 131` is the evidence that `app.py` was read. If that number were
  0, or the `Files skipped` list were not empty, the same green run would mean something else.
- **"No issues" is Bandit's opinion of a narrow set of patterns.** It did not flag the empty-string key fallback
  on line 13, the logout route without a login check, or anything the analysis in Part 2 found, because none of
  those are patterns it tests for. A clean scan says the code has none of Bandit's known bad shapes. It does not
  say the description is true.
- **The first run's red was honest, and the second's green was honest. Neither said what I expected it to.** Both
  times the only way to know what happened was to read the step log and the branch, not the colour.

## The negative control

Run locally, Wed 21 Oct 2026, in a scratch virtualenv with Bandit 1.9.4:

| Input | Bandit's result | Exit code |
|---|---|---|
| `bad.py`, two lines, `subprocess.call(..., shell=True)` | B404 and B602 reported | 1 |
| `project-01/source/` | `No issues identified`, 131 lines | 0 |

The control shows the scanner can fail, which is the only way to know that a clean result on the real input
means anything.
