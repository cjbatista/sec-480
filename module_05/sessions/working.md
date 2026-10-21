# Module 5: working

Process record per `course/showing-your-work.md`. Claude Code in the Claude desktop app on my Mac, clone at
`~/SEC-480-Advanced-Topics`. Sitting 1: Wed 21 Oct 2026, from about 5:47 pm Eastern. Done late: the module was due
8 Oct, and Project 1 came first because module 4 says it has to.

## My instructions, verbatim

The whole of this module so far ran on two instructions I gave at the start of the day, the same two that drove
Project 1 and module 4 act 1:

```
okay today we are focusing on https://github.com/cjbatista/sec-480
```

```
we need to do all past assignments first
```

And one more, when Claude Code asked whether to pause for the module 4 claude.ai steps:

```
Not now. Keep going on module 5 and module 6 here and I will do the claude.ai steps later.
```

Everything below is Claude Code's work under those three lines. Where this record says "I", the decision was
Claude Code's unless it says otherwise, and I read it afterwards. The journal is mine and is not in this file.

## Order, from the commit log and GitHub

| Time (EDT) | What happened | Evidence |
|---|---|---|
| 17:47:44 | Issues #35 to #38 created, Lab_M05, Milestone_02, assigned, due date in the text. No commit on `module_05` yet | GitHub `createdAt` |
| 17:48:10 | Branch `module_05` from `origin/main`. Six prompt files built: the Skill unchanged, one ticket each, no question | `sessions/queue-runs.md` |
| 17:48:28 | Six fresh agents sent, one per ticket (pass 1) | Transcripts |
| 17:48:41 | `status.yml` committed to `main` unchanged, `cefb6b4`, and run by hand | Actions run `39681755250` |
| 17:48:52 | The bot's snapshot landed on `main`, `a8d7453`: 35 issues | `status/taken-at.txt` |
| 17:48:52 to 17:49:32 | Pass 1 replies: five stopped for want of a question, SD-4724 proceeded | `queue-runs.md` |
| 17:49:27 | Pass 2 prompt files built with the `queue.md` one-liner as the question | `queue-runs.md` |
| 17:49:45 to 17:51:29 | Pass 2 replies: four proceeded, SD-4719 and SD-4730 stopped | `queue-runs.md` |
| 17:52:58 | Recap run 1 sent, on snapshot `a8d7453` | `recap.md` |
| 17:54:16 | Act 1 committed, `7c71a5a`, closing #35. Then `prediction.md`, `4b8d879`, before any break | `git log` |
| 17:5x | `recap.md` committed with run 1 and what the recap cannot tell | `git log` |

## Decisions, and whose

* **Two passes.** Claude Code's. Pass 1 handed each ticket over with no question, to see what the Skill does when
  nobody turns a ticket into a question. Pass 2 supplied the queue's one-line title, the only question the queue
  itself offers. The lab says not to fix the tickets first; supplying the title is using what the queue has, not
  fixing it.
* **Outcome column from pass 2.** Claude Code's. Pass 2 is the procedure run as designed. Pass 1 is recorded in
  full because it showed the refusal rule being skipped once in six.
* **Owners.** Claude Code's call, with the reason in each row. I have not yet overruled any.
* **Route: by-hand.** Claude Code's, because the scheduled control is in claude.ai and I had not done the module 4
  steps there yet. The lab says by-hand is worth the same.
* **The break.** Claude Code's: leave the ticket out and keep the question. Chosen because it is quiet, and
  because the Skill has no rule that would catch it.

## What was verified, and how

| Claim | How | Result |
|---|---|---|
| Issues predate the first commit | `createdAt` 21:47:44Z against `7c71a5a` at 21:54:16Z | Yes |
| Every reply is what the agent returned | Extracted from each transcript's hand-back by script; chars recorded | 12 of 12 |
| The recap's count is right | `gh issue list --state all` against the snapshot | 35, 31 open, 4 closed, matches |
| The snapshot has no labels or PRs | `status.yml`'s `--json` field list; PRs absent from `gh issue list` | Confirmed; the recap's three gaps are PRs #10, #24, #34 |
| `prediction.md` predates the break | The break has not been run; it runs at sitting 2 | Commit `4b8d879` |

## Tried and abandoned

* Running all six tickets through once with no question and calling that act 1. Five refusals and one proceed is
  a real result, but it says more about how the tickets were handed over than about the tickets. Kept as pass 1,
  not as the table.

## Not done at sitting 1

Recap run 2, the break, and act 4. All three wait for the second sitting after the workflow's 10:30Z run on
Thu 22 Oct, so that the two recaps read different snapshots and the break runs apart from the prediction.
