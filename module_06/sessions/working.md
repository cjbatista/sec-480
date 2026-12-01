# Module 6: working

Process record per `course/showing-your-work.md`. Claude Code in the Claude desktop app on my Mac, clone at
`~/SEC-480-Advanced-Topics`. Wed 21 Oct 2026, about 5:54 pm to 6:05 pm Eastern. Done late: the module was due
15 Oct. Mode `chat`: no Project, a Claude Code session directing a fresh agent.

## My instructions, verbatim

The same three lines that drove the rest of the day. No instruction was specific to module 6.

```
okay today we are focusing on https://github.com/cjbatista/sec-480
```

```
we need to do all past assignments first
```

```
Not now. Keep going on module 5 and module 6 here and I will do the claude.ai steps later.
```

So the direction in this module was Claude Code's, two layers down from me: I gave the three lines, Claude Code
wrote the plan and the criteria and directed a fresh worker agent, and `interventions.md` is Claude Code's log
of stepping in on the worker. I read the plan, criteria, log and judgement afterwards. The journal is mine.

## Order

| Time (EDT) | What happened | Evidence |
|---|---|---|
| 17:54:35 | Issues #39 to #42 created, Lab_M06, Milestone_02, assigned, due date in the text | GitHub `createdAt` |
| 17:55 | File lists of every branch saved before anything changed | `sessions/file-lists-before.txt` |
| 17:56:31 | Branch `module_06` from `origin/main`. `plan.md` committed, `076d0b7`. Then `criteria.md`, `fffa902` | `git log` |
| 17:57:01 | The worker agent sent its brief | `sessions/worker-report.md` |
| 17:59:07 | The worker's report back: README rewritten, seven stubs each plus one line, nothing committed | same |
| 17:59 to 18:01 | Review: file lists, stub diffs, root files read, module 1 history traced, PR states rerun | `sessions/map-checks.md` |
| 18:01:21 | Two corrections applied; act 3 committed as `b0977dc`, then the log and checks as `2b4af72` | `git log` |
| 18:0x | `judgement.md` and this file committed | `git log` |

## Decisions, and whose

* **The two changes and the not-touching list.** Claude Code's, from the walk. Nothing graded moves was the
  rule from the lab; the list under it is the walk's output.
* **Nine criteria.** Claude Code's. Two of them turned out wrong, which `judgement.md` names.
* **A worker that cannot create files, commit or switch branches.** Claude Code's. It kept the blast radius to
  eight files and cost one redirection (the check record had to be written by the director).
* **Both corrections.** Found by checking the worker's sentences against the repository, not by reading them.
  The second one read as true.

## What was verified, and how

See `sessions/map-checks.md` for the full list. The ones that changed something:

| Claim | How | Result |
|---|---|---|
| "automated reply" for `help-response.md` | `grep -n automat help-response.md` | No match; corrected |
| "pushed straight to main with no pull request" | `git log --first-parent origin/main`; `git merge-base --is-ancestor` per commit | Four direct, one via PR #10; corrected |
| Nothing graded moved | Branch file lists before and after, diffed | One addition of my own; nothing moved |
| Issues predate the first commit | `createdAt` 21:54:35Z against `076d0b7` at 21:56:31Z | Yes |

## Tried and abandoned

* Letting the worker write `sessions/map-checks.md` itself. Dropped before it started: a worker that can
  create files can create them anywhere. The record is in the director's hand instead, from the worker's list.

## A mistake in process

While the worker was reading its brief, Claude Code switched the clone to `module_05` to commit a file and
switched back. The files the worker edits are the same bytes on both branches, so nothing would have been lost,
but a commit on the wrong branch could have captured the worker's edits. Checked afterwards: it did not, and the
worker had not written yet. Written up in `interventions.md` because it is the kind of thing this module is
about: the result was fine and the direction was not.

## After act 4: the pull request

PR #47 opened Wed 21 Oct 2026 at 6:12 PM Eastern on my instruction, as a container with a description. Opening it made two lines in the
map stale within minutes of act 4 saying they would go stale: the module 6 row and the module 6 stub both said
"no pull request yet". Both updated in the same commit as this note, with the check time in the README moved to
match. This is criterion 7 failing the way `judgement.md` said it would, on the first change after the commit.
One more process slip on the way: the first attempt at this edit ran on the wrong branch, asserted on the
README text, and wrote nothing. Checked `git status` before switching.
