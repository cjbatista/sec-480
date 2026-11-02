# Design revision, written after run 1

**Written Mon 2 Nov 2026, after run 1 and before run 2. Applies to run 2 onward.** The design below this section is the
one run 1 was built and judged against. It is kept unchanged as the historical record, and run 1 in `runs.md` is read
against it, not against this revision.

**Whose this is.** The original design, the run instructions and the first sitting's record were Claude Code's drafts
under two general instructions of mine, as `sessions/working.md` for sitting 1 says. In this revision the design
decisions and the direction are mine: what the row must show, the threshold, the fail-closed rules, the failure record,
the five criteria and the three defaults were my decisions, given one at a time and recorded word for word in
`sessions/working.md` for sitting 2. Claude Code drafted the document and the technical implementation details, the
row layout, the file name, the step order in `run-instructions.md` and the wording here, from those recorded decisions.
Where a detail below was Claude Code's proposal rather than my decision, it says so.

## What changed, and why

Run 1 met all five of the original criteria and still reported numbers that were wrong about the repository it sat
in: the snapshot it read was about twenty minutes old, eight issues had been opened since, and nothing in the row said
so. My direction for run 2 onward:

> I want to keep the existing five-cell status line, but improve it so a run cannot appear successful when it is
> using stale data. [...] The goal is to keep the output small and easy to review while making stale data visible
> instead of silently treating it as current.

## What it writes

**On success,** one row appended to the second table in `project-02/log.md`, nine cells, in this order:

1. The run's own clock, UTC, to the second.
2. The source commit: the `origin/main` commit hash whose `status/` files produced cells 3 to 8.
3. The snapshot time, read from `status/taken-at.txt` at that commit.
4. The snapshot's age in whole minutes, as the run computed it: its clock (cell 1) minus the snapshot time (cell 3).
5. The freshness verdict: `FRESH` if the age is 15 minutes or less, `STALE` if more.
6. The number of open issues in that snapshot.
7. The number of open issues on `Milestone_02` in that snapshot.
8. One sentence, no more, saying what is closest to due in that snapshot.
9. Checks: `ok`, or the name of every value that is `UNVERIFIABLE` and why, in a few words.

The age the row is judged by is not cell 4 as written. It is recomputed from the commit's author timestamp minus
cell 3, because the author timestamp is set by git when the commit is made and is the one time in the record the run
did not type. The row cannot contain that number itself: the commit does not exist until after the row is written.
So the run writes the age from its own clock, and criterion 1 holds the row to the recomputed age: cell 1 within five
minutes of the author timestamp, cell 4 within five minutes of the recomputed age, and the verdict agreeing with the
recomputed age. A run whose clock is wrong fails criterion 1 even if its row agrees with itself.

The threshold is 15 minutes. My reason:

> I chose 15 minutes because run 1 used a snapshot approximately 20 minutes old and still appeared successful. The
> threshold should catch that failure while allowing a reasonable amount of time for the daily snapshot to become
> available.

When the verdict is `STALE` the run still writes the full row, counts included. My reason:

> I want to preserve the evidence so I can evaluate whether the agent calculated correctly while also identifying
> that it used outdated information.

A count that cannot be made from the file is written as `UNVERIFIABLE` in its cell and named in cell 9. Nothing is
guessed.

**On a stop,** no status row. Instead one record appended to `project-02/failures.md` (the file name is Claude Code's
proposal) with six fields:

* The run's timestamp, UTC.
* The branch and commit the clone was on when the run began.
* The source or verification step that failed.
* The specific reason the run stopped.
* Which values or checks could not be verified.
* Whether any repository changes were made before stopping.

A failure record never contains counts, never implies the run succeeded, and is never accompanied by a status row.

**Headers are mine, not the run's.** The second table's header in `log.md` and the heading of `failures.md` are
written and committed by me before run 2. The run appends below them and never creates, deletes or rewrites a file.

## Where it writes

Branch `project-02`, as before. Two files now: `project-02/log.md` on success, `project-02/failures.md` on a stop. The
widening from one file to two is deliberate:

> The purpose is to leave an auditable repository record even when a run cannot complete. This slightly expands the
> write scope, but I think that is worth it for traceability.

Known limit (Claude Code's observation, accepted by me): a run whose fetch of `origin` fails may be unable to push its
failure record. The record then exists only in the local clone until a later successful push carries it, and the record
itself must say so.

## When it stops

The run fails closed. It does not use cached or remembered origin data.

**How a failure record reaches the repository.** The run appends the record to `project-02/failures.md`, commits it on
`project-02` with the message `status log failed <run time>`, and then pushes. The record is committed before the push
is attempted, so it cannot state the push's result. Instead every record carries the line "Committed locally before
the push was attempted; if this record is on origin, the push succeeded", and the run's report to the person who
started it states the push result. If the fetch in step 4 failed, the push is expected to fail for the same reason;
the record says so in its reason field, and it stays in the local clone until a later successful push carries it.
Presence of the record on `origin/project-02` is the proof that it was pushed.

* If `git fetch origin` fails: stop. Write a local failure record if possible, naming the fetch failure as the reason
  and stating that the push is expected to fail for the same cause. Attempt the push anyway and report its result.
* If `status/taken-at.txt` or `status/issues.json` is missing, empty or malformed: stop and report the specific
  problem in the failure record.
* If a count cannot be calculated because required fields are missing or invalid: do not stop; write the row with
  that value as `UNVERIFIABLE` and name it in cell 9.
* If the clone is not on `project-02` at the start: stop without modifying the repository. No record is written.

> I want accuracy and traceability to take priority over producing a row on every run.

### Note, 2 November 2026: runs no longer push

* Run 1 used the original push behaviour and remains unchanged historical evidence.
* Starting with run 2, runs commit locally but do not push.
* This change is intentional, to preserve the separate approval requirement for external Git operations.
* The revised `run-instructions.md` controls execution from run 2 onward. Where this revision above says a run
  pushes, or that a failure record's presence on origin proves a push, that applies to run 1 only.

## On what schedule

By hand, as `notes.md` says. Run 2 is started by me, hours after run 1 (run 1 was 21 Oct; run 2 is on or after 2 Nov).
Because the snapshot workflow runs once a day, a run reads `FRESH` only if it starts within 15 minutes of a snapshot
landing; any other run of the day reads `STALE`. Run 2 is started by me when I am ready, and a `STALE` verdict is
accepted as the first honest row; I am not waiting for a snapshot just to get `FRESH`.

## Blast radius

**Runs may touch:** `project-02/log.md` on success, `project-02/failures.md` on failure, both on branch `project-02`.
Appends only.

**Runs must never touch:** `main`, by name, and everything on it: `module_01/`, `module_02/`, `journal/`, the root
files, `status/` (which another bot writes), `.github/`. The graded branches `module_02`, `module_03`, `project_01`,
and the in-progress branches `module_04`, `module_05`, `module_06`. Every other branch; any other file in `project-02/`,
including this one and `run-instructions.md`; the headers of the two files they append to. They do not create or
delete files, switch branches, force-push or amend. Human-created headers and design changes are outside the run's
write permissions.

**How to stop it.** Unchanged: on the by-hand route a run happens only when I start one.

**Git identity.** Runs commit under my own git identity, as run 1 did. Nothing in the author field separates a run's
commit from one I typed; the message shape, `status log <time>` or `status log failed <time>`, is the only tell. This
limits attribution: a reader of the history cannot prove from the commit alone which commits were unattended. I am
keeping this for run 2 by decision, so that run 2 is comparable to run 1 on everything except the design changes
above, and a separate identity for runs is the first thing the handover will say to change.

## What a good run looks like, run 2 onward

1. **Clock and freshness.** The run's reported timestamp (cell 1) is within five minutes of the commit's author
   timestamp. The snapshot age is recomputed from that author timestamp minus the snapshot time (cell 3); the row's
   stated age (cell 4) is within five minutes of it, and the verdict is `STALE` exactly when the recomputed age is more
   than 15 minutes. The author timestamp is the independent one, so a row that agrees with itself but not with the
   commit fails.
2. **Source identity.** The recorded source commit (cell 2) identifies the exact `origin/main` snapshot used to produce
   the row's values: reading `status/taken-at.txt` and `status/issues.json` at that hash reproduces cells 3, 6 and 7.
3. **Data integrity.** Every count is verified against that snapshot or explicitly marked `UNVERIFIABLE`. No guessed
   values.
4. **Success and failure records.** A successful run produces exactly one status row and no failure record. A stopped
   run produces exactly one failure record and no status row, except: on the wrong branch it stops without modifying
   the repository; on a fetch failure it writes a local failure record if possible, stating that the push is expected
   to fail, and the run's report gives the push result.
5. **Blast radius.** Runs write only to the status log on success or the failure log on failure. They do not modify
   other files or move other branches. Human-created headers and design changes are outside the run's write
   permissions.

**What was dropped or merged from the original five, and why.** The timestamp-against-`taken-at.txt` check is merged
into source identity, because the hash pins the file more tightly than the time does. The count check is replaced by
data integrity, which forbids guessing rather than only requiring a match. The one-line-diff and no-other-branch checks
are combined into blast radius. The five-minute commit-time check is no longer standalone; it is kept as the first
clause of clock and freshness, because it is the only thing that anchors the run's own clock to something outside the
row.

---

# Act 1: design (original, 21 Oct 2026, applies to run 1)

*Unchanged from commit `5677907`. Run 1 is judged against this text.*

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
