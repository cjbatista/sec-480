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

## Run 2

Pending: Thu 22 Oct 2026, after the status workflow's 10:30Z snapshot, so that cell 2 changes.
