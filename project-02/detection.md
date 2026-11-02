# Act 3: how I would know

The break was my choice: a source that has stopped updating. The facts below were read from the branch by Claude Code
after the run; the judgements in sections 3 and 4 are mine.

## 1. What went wrong

The snapshot the log reads, `status/taken-at.txt` and `status/issues.json` on `origin/main`, stopped changing. On
2 Nov 2026 the daily snapshot landed at 20:27:18 UTC as commit `3a38857` and nothing replaced it. Run 2 read it at
22:03 UTC. The break run read the same commit again at 22:10 UTC, with the committed `run-instructions.md` unchanged
and no file altered to force it: `git ls-remote origin refs/heads/main` returned `3a38857` at 22:09:55 UTC, so the run
simply did what it always does against a source that had not moved. To reproduce: start a run any time before the next
snapshot lands and compare its row with the previous one.

## 2. What the output looks like, against a good run

Run 2 is the good run. The break run is the row under it. Both at `project-02/log.md`; commits `f62de1a` and `9cd75e9`.

| Cell | Run 2 (`f62de1a`) | Break run (`9cd75e9`) | Same? |
|---|---|---|---|
| 1 Run time | 2026-11-02T22:03:13Z | 2026-11-02T22:10:23Z | no |
| 2 Source commit | `3a38857acfcefbbca208a3f9b1b69783a701d76e` | `3a38857acfcefbbca208a3f9b1b69783a701d76e` | **yes** |
| 3 Snapshot time | 2026-11-02T20:27:18Z | 2026-11-02T20:27:18Z | **yes** |
| 4 Age (min) | 95 | 103 | no |
| 5 Freshness | STALE | STALE | yes |
| 6 Open | 41 | 41 | **yes** |
| 7 Milestone_02 open | 20 | 20 | **yes** |
| 8 Closest to due | Milestone_03 ... also past due. | identical sentence | **yes** |
| 9 Checks | ok | ok | yes |
| Commit author time | 22:04:13Z | 22:11:13Z | no |

Both rows pass all five criteria. The break run's age recomputed from its author time is 103 minutes, matching the
row; its cell 1 is 50 seconds before the author time. Nothing in either row, on its own, is wrong.

**Did the process detect that the source had stopped updating? No.** It said `STALE` in both rows, but it said `STALE`
in run 2 as well, when the source was merely late in the day and working. The freshness check measures age, not
movement. The run has no memory of the previous row, nothing in the instructions compares a row with the one above it,
and no cell says "same snapshot as last time". Each row, read alone, looks like a healthy run reporting old data,
which is exactly what the row before it looked like.

What the process did do, by my design, is write the evidence that makes detection possible afterwards: cell 2 and cell
3 are identical across the two rows, and the rows carry different run times. A row without those cells, the original
five-cell design, would have shown only identical counts and a different time, which a reader could also explain as
"nothing changed in the repository".

## 3. What in the repository would give it away

The evidence is in `project-02/log.md` and the Git history. Comparing the Run 2 row with the break-run row shows that
both used source commit `3a38857`, the same snapshot timestamp (`20:27:18 UTC`), and identical issue counts. The run
timestamps changed, but the source did not. The process reported STALE on both runs without identifying that the source
had stopped updating. A person reviewing the repository afterward could detect the problem by comparing the two rows.

*(My words, 2 Nov 2026.)*

## 4. How long it would take me to notice, honestly

I cannot say exactly how long it would take me to notice. If I were not regularly checking the repository or comparing
consecutive runs, I could go a week before noticing. The process does not alert me that the source has stopped
updating, so I would have to notice the repeated snapshot timestamp and source commit myself.

*(My words, 2 Nov 2026.)*
