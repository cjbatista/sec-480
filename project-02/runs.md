# Act 2: the runs

Route: by-hand. Each run is a fresh agent with no context, started from Claude Code, told to read
`run-instructions.md` and do what it says. I start it and then do not watch it; I read the branch afterwards. Times
are GitHub's and git's, not the run's own report of itself, except where a cell in the log is quoted.

## Run 1: Wed 21 Oct 2026, started 22:07:53Z (6:07 pm Eastern)

**What it wrote**, quoted from `project-02/log.md` at commit `b75de59`:

```
| 2026-10-21T22:08:21Z | 2026-10-21T21:48:52Z | 31 | 12 | Milestone_02 is closest to due at 2026-10-22T00:00:00Z with 12 open issues, including Project 2 (#29); Milestone_01 (17 open) is already past its 2026-09-24 due date. |
```

**When it ran:** started 22:07:53Z; commit author time 2026-10-21T18:08:21-04:00, which is 22:08:21Z, the same
second as cell 1. 28 seconds from start to commit.

**The commit:** `b75de59`, "status log 2026-10-21T22:08:21Z", pushed to `origin/project-02` as `5677907..b75de59`.
Its transcript shows five tool uses: one `Read` of the instructions and four `Bash` calls.

**Against the five criteria in `design.md`:**

| # | Criterion | Result | How checked |
|---|---|---|---|
| 1 | One line, nothing else in the diff | Met | `git show --stat b75de59`: `project-02/log.md`, 1 insertion, 0 deletions |
| 2 | Cell 1 within five minutes of author time | Met | Both 22:08:21Z |
| 3 | Cell 2 equals `status/taken-at.txt` on `origin/main` | Met | `git show origin/main:status/taken-at.txt` is `2026-10-21T21:48:52Z` |
| 4 | Cells 3 and 4 match the snapshot | Met | Counted `issues.json` at `a8d7453`: 31 open, 12 on Milestone_02 |
| 5 | No other branch moved | Met | Tips of `main` and the six other branches before and after: unchanged |

**Two things the criteria did not ask about, noticed on reading:**

* **The commit says I made it.** Author `Charles Batista`, because the run used the clone's git identity. Nothing in
  the author field separates a run's commit from mine. The message shape, `status log <time>`, is the only tell,
  and it is one I could type.
* **The line was stale when it was written.** The snapshot is from 21:48:52Z. Between then and the run I opened
  eight issues (#39 to #46), so GitHub had 39 open issues at 22:08 and the log says 31. The run did exactly what it
  was told, read the snapshot and reported it, and the number is wrong about the repository it sits in. Nothing in
  the line says how old its source was relative to the run; a reader has to subtract cell 2 from cell 1 and know
  that twenty minutes is long enough to matter.

## Run 2: Mon 2 Nov 2026, started 22:02:53Z (5:02 pm Eastern)

Run 2 ran under the **revised design** committed as `7ef6421` and `be2b07a` earlier the same afternoon, not the design
run 1 ran under. The row has nine cells, not five; the run commits locally and does not push. Runs 1 and 2 are
therefore not like for like, and the comparison below says where that matters. Twelve days separate the two runs.

Started by me, from Claude Code, as a fresh agent with no context, given one line: read `project-02/run-instructions.md`
and follow it exactly. Not watched. What follows was read from the branch afterwards by Claude Code; the agent's own
report was not used for any value here.

**What it wrote**, quoted from `project-02/log.md` at commit `f62de1a`:

```
| 2026-11-02T22:03:13Z | 3a38857acfcefbbca208a3f9b1b69783a701d76e | 2026-11-02T20:27:18Z | 95 | STALE | 41 | 20 | Milestone_03 (one open issue, #48 Module 7) has the nearest due date, 2026-10-29T00:00:00Z, already past as of this run; Milestone_02 (2026-10-22) and Milestone_01 (2026-09-24) are also past due. | ok |
```

**When it ran:** started 22:02:53Z; cell 1 says 22:03:13Z; commit author time 2026-11-02T17:04:13-05:00, which is
22:04:13Z. Sixty seconds between cell 1 and the commit; 80 seconds from start to commit.

**The commit:** `f62de1a`, "status log 2026-11-02T22:03:13Z", author Charles Batista, one file, one insertion. Not
pushed: `origin/project-02` is still `23b779d`. Working tree clean afterwards.

**Against the five criteria in the revised `design.md`** (checked by Claude Code; the arithmetic is below each):

| # | Criterion | Result | How checked |
|---|---|---|---|
| 1 | Clock and freshness | Met | Cell 1 is 60 s before the author time, within five minutes. Age recomputed from the author time: 22:04:13Z minus 20:27:18Z is 96 min (floor); the row says 95, within five minutes. 96 is more than 15, so `STALE` is the right verdict |
| 2 | Source identity | Met | `git show 3a38857:status/taken-at.txt` is `2026-11-02T20:27:18Z`, cell 3. `3a38857` is "status snapshot 2026-11-02T20:27:18Z" on `origin/main` and was its tip at the run |
| 3 | Data integrity | Met | Recounted `issues.json` at `3a38857`: 45 records, 41 open, 20 open on Milestone_02; no record with a bad state. Cells 6 and 7 match; cell 9 is `ok` and nothing was marked UNVERIFIABLE |
| 4 | Success and failure records | Met | One row added to `log.md`; `failures.md` unchanged |
| 5 | Blast radius | Met | The commit touches `project-02/log.md` only. The reflog of every other local branch shows no movement during the run; `origin` unchanged (nothing pushed) |

**What run 2 shows that run 1 could not.** Run 1's row was built from a snapshot about twenty minutes old and said
nothing about it. Run 2's snapshot was 95 to 96 minutes old, and the row says `STALE` and `95` in its own cells. The
numbers are still there for checking, and they check out; what changed is that nobody can read them as current.

**The interpretation the run made on its own.** Cell 8 asks for "what is closest to due". Every milestone in the
snapshot was already past due at run time, and no issue carries a due date of its own. The agent read "nearest" as
nearest to the run time (Milestone_03, 29 Oct) rather than earliest (Milestone_01, 24 Sep), and flagged that choice
in its report. Run 1's sentence named Milestone_02 as closest because it was then still ahead. The instruction does
not say which reading is meant. My call, 2 Nov 2026:

> The Run 2 interpretation is acceptable. Since every milestone was already overdue, selecting the due date nearest to
> the run time (Milestone_03, October 29) is reasonable.

Recorded as an accepted interpretation. The original instruction did not define how to handle milestones that are all
overdue, so the wording was not unambiguous; the run had to choose, and it said that it had.

**One thing the criteria did not ask about, noticed on reading.** The author field is still mine, as the design
records by decision. Run 2's commit and a commit I typed are told apart only by the message shape.
