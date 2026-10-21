# Act 1: design

Written Wed 21 Oct 2026, about 6:08 pm Eastern, before anything that runs exists. The only files in `project-02/`
are this one, `notes.md`, and `run-instructions.md`, which is the text each run is given and has not been given to
anything yet.

## What it writes

One line appended to `project-02/log.md`, a Markdown table row with five cells, in this order:

1. The run's own clock, UTC, to the second.
2. The time of the latest status snapshot on `main`, read from `status/taken-at.txt` on `origin/main`.
3. The number of open issues in that snapshot, read from `status/issues.json`.
4. The number of open issues on `Milestone_02` in that snapshot.
5. One sentence, no more, saying what is closest to due in that snapshot.

Then one commit on the `project-02` branch whose message is `status log <cell 1>`, pushed to `origin`. Somebody
producing one of these by hand with the same snapshot would write the same four numbers and a sentence that says
the same thing; only the first cell and the wording of the fifth would differ.

The file starts with a heading and a table header, written by me now. Everything below the header is written
by runs.

## Where it writes

The file `project-02/log.md`, on the branch `project-02`, and nothing else. The run reads from `origin/main` and
writes to `project-02`. It is the same branch this project's deliverables are on, by choice: the pull request then
holds the runs' commits beside the write-up. The cost is that a run and I could commit to the same branch at the
same time, so I do not commit to `project-02` while a run is in progress.

## On what schedule

Twice, by hand, hours apart: the first run tonight, Wed 21 Oct 2026, as soon as this file is committed, about
6:15 pm Eastern; the second on Thu 22 Oct after the status workflow's 6:30 am Eastern snapshot, so that the
second run reads a different snapshot from the first. The route is by-hand, as `notes.md` says, because the
scheduled control lives in claude.ai and I have not set it up there yet. If I had, the frequency would be Daily.

## Blast radius

**Allowed to touch:** `project-02/log.md` on branch `project-02`. One file, one branch.

**Must never touch:** `main`, by name, and everything on it: `module_01/`, `module_02/`, `journal/`, the root
files, `status/` (which another bot writes), `.github/`. The graded branches `module_02`, `module_03`, `project_01`,
and the in-progress branches `module_04`, `module_05`, `module_06`. Any file in `project-02/` other than `log.md`,
including this one. It does not create files, delete files, switch branches, force-push, or amend.

**How to stop it.** On the by-hand route there is nothing to stop: a run happens only when I start one. If it
were scheduled, stopping it would be the task's toggle set to Paused, and the proof it had stopped would be
`log.md` ceasing to grow.

## What a good run looks like

1. Exactly one line is added to `project-02/log.md`, and the commit's diff touches no other line and no other file.
2. The line's first cell is within five minutes of the commit's author time.
3. The line's second cell equals `status/taken-at.txt` on `origin/main` at the time of the run.
4. The open counts in cells 3 and 4 equal what `status/issues.json` on `origin/main` held at the time of the run,
   checked by counting the file at that commit.
5. The commit is on `project-02` only: `origin/main` and every other branch have the same tip before and after.
