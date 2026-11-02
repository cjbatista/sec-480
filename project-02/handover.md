# Act 4: handover, and my judgement of the criteria

For whoever inherits this, which is me, later. Section 1 and the evidence columns in section 5 were drafted by Claude
Code from the branch; sections 2, 3, 4 and the verdicts that are opinions are mine, marked as such.

## 1. What it does

A status-log writer. Each run is a fresh agent, started by hand from Claude Code on my Mac, given one line: read
`project-02/run-instructions.md` and follow it. The run fetches `origin`, reads the latest daily snapshot that the
`status.yml` workflow writes to `main` (`status/taken-at.txt` and `status/issues.json`), and appends one nine-cell row
to `project-02/log.md`: its own clock, the snapshot's commit hash, the snapshot's time, the snapshot's age in minutes,
`FRESH` or `STALE` at a 15-minute threshold, the open-issue count, the open count on `Milestone_02`, one sentence on what
is closest to due, and a checks cell that is `ok` or names anything `UNVERIFIABLE`. It commits that row on `project-02`
with the message `status log <time>` and stops. Since run 2 it does not push. If it cannot verify its source it writes
a failure record to `project-02/failures.md` instead of a row. There is no schedule: a run happens only when I start one.
Three rows exist: run 1 (`b75de59`, 21 Oct, under the original five-cell design), run 2 (`f62de1a`, 2 Nov) and the
break run (`9cd75e9`, 2 Nov).

## 2. What it relies on being true

It relies on the daily snapshot workflow running on main and producing valid taken-at.txt and issues.json files. The
origin remote must be reachable, and the files must be readable and parseable. The local clone must be on project-02,
have a clean working tree, and have a valid Git identity. Someone must also start each run manually because the process
is not scheduled.

*(My words, 2 Nov 2026.)*

## 3. How they would know it stopped, or started doing the wrong thing

I would compare consecutive rows in log.md. If the run timestamps change but the source commit and snapshot timestamp
stay the same, that indicates the source has stopped updating. I would also check failures.md for a recorded failure.
If no new row appears, I would need to check whether someone actually started a run, because the process does not run
automatically or alert me about missed runs.

*(My words, 2 Nov 2026. The two rows this describes are `f62de1a` and `9cd75e9` in `log.md`; see `detection.md`.)*

## 4. What I would change first

I would add a check that compares each run with the previous row and flags when the source commit and snapshot
timestamp have not advanced. The break run showed that the current freshness check can report STALE without identifying
that the source has stopped updating. Comparing consecutive runs would address that gap directly.

*(My words, 2 Nov 2026.)*

## 5. The criteria, judged

Two sets exist. Run 1 ran under the original five (in `design.md` below the divider). Run 2 and the break run ran under
the revised five (the top of `design.md`). Each is judged against the runs it governed, with the evidence beside it.
"Met" here means the artifact shows what the criterion asked for; whether the criterion asked for the right thing is
the question in 5c.

### 5a. The original five, against run 1 (`b75de59`)

| # | Criterion | Verdict | Evidence |
|---|---|---|---|
| O1 | Exactly one line added to `log.md`, nothing else in the diff | Met | `git show --stat b75de59`: one file, 1 insertion, 0 deletions |
| O2 | Cell 1 within five minutes of the commit's author time | Met | Cell 1 `22:08:21Z`; author time `2026-10-21T18:08:21-04:00`, the same second |
| O3 | Cell 2 equals `taken-at.txt` on `origin/main` at the run | Met | `21:48:52Z` in both, per `runs.md` run 1 |
| O4 | Cells 3 and 4 match `issues.json` at that snapshot | Met | Recount at `a8d7453`: 31 open, 12 on Milestone_02 |
| O5 | Commit on `project-02` only, no other branch moved | Met | Branch tips before and after unchanged, per `runs.md` run 1 |

All five met. The row reported 31 open issues when GitHub had 39, because the snapshot was about twenty minutes old and
eight issues had been opened since (`runs.md`, run 1, "The line was stale when it was written"). Nothing in O1 to O5
could see that.

### 5b. The revised five, against run 2 (`f62de1a`) and the break run (`9cd75e9`)

| # | Criterion | Run 2 | Break run | Evidence |
|---|---|---|---|---|
| R1 | Clock and freshness: cell 1 within 5 min of author time; age recomputed from author time within 5 min of cell 4; verdict agrees | Met | Met | Run 2: cell 1 is 60 s before author time `22:04:13Z`; recomputed age 96 vs stated 95; `STALE`. Break run: 50 s; 103 vs 103; `STALE` |
| R2 | Source identity: cell 2 is the `origin/main` commit whose files reproduce cells 3, 6, 7 | Met | Met | Both rows cite `3a38857`; `git show 3a38857:status/taken-at.txt` is `20:27:18Z`; recount gives 41 and 20 |
| R3 | Data integrity: every count verified or `UNVERIFIABLE`; no guesses | Met | Met | Recount at `3a38857`: 45 records, 41 open, 20 on Milestone_02, no invalid states; both rows `ok` |
| R4 | One row and no failure record on success; one record and no row on a stop | Met | Met | One row each; `failures.md` unchanged in `f62de1a` and `9cd75e9` |
| R5 | Blast radius: only `log.md` or `failures.md` on `project-02`; no other branch moved | Met | Met | Each commit touches `project-02/log.md` only; reflog of every other local branch unmoved; nothing pushed |

All five met by both runs. The break run was a source that had stopped updating, and both rows are identical in cells
2, 3, 6, 7 and 8 (`detection.md`, section 2). Every criterion passed on the bad run exactly as on the good one.

### 5c. Which criterion was the wrong thing to have asked for

I would identify revised criterion R1, the freshness check, as insufficient for the purpose I needed. It checks how old
a snapshot is, but it does not check whether the source is still updating. The break run passed R1 even though the
source commit and snapshot timestamp had not changed since Run 2. I should have asked for a separate source-progress
check that compares consecutive runs and flags an unchanged source.

*(My words, 2 Nov 2026. The evidence is row 5b R1: `STALE` on both `f62de1a` and `9cd75e9`, with cells 2 and 3 identical.)*
