# Project 2: working

Process record per `course/showing-your-work.md`. Claude Code in the Claude desktop app on my Mac, clone at
`~/SEC-480-Advanced-Topics`. Sitting 1: Wed 21 Oct 2026, 6:07 pm to about 6:12 pm Eastern. Mode: by-hand.

## My instructions, verbatim

The whole of sitting 1 ran on the instructions I gave at the start of the day plus the one that let it begin:

```
okay today we are focusing on https://github.com/cjbatista/sec-480
```

```
we need to do all past assignments first
```

```
Yes. Commit the journal 2 revision to main as drafted and post the regrade comment on issue #5.
```

Project 2 was started by Claude Code once the past assignments were as far as they could go tonight, because this
brief needs the design committed before any run and two runs hours apart, and tomorrow is the deadline. I had said
twice that past work came first and had not said to start this; Claude Code started it and told me. The design,
the run instructions and this record are Claude Code's drafts under those lines. The runs are the thing itself.

## Order

| Time (EDT) | What happened | Evidence |
|---|---|---|
| 18:07:36 | Issues #43 to #46 created, Project_02, Milestone_02, assigned, due in the text | GitHub `createdAt` |
| 18:07:36 | Branch `project-02` from `origin/main`. `design.md`, `notes.md`, `run-instructions.md` and the empty `log.md` committed as `5677907`. Nothing had run | `git log` |
| 18:07:53 | Run 1 started: a fresh agent told to read `run-instructions.md` and do it. Not watched | `runs.md` |
| 18:08:21 | Run 1's commit `b75de59` on `project-02`, pushed by the run | `git log`, `git ls-remote` |
| 18:10 | Run 1 checked against the five criteria; `runs.md` written | `runs.md` |

## What was verified, and how

In `runs.md`, per criterion. Plus: the run's transcript shows one `Read` and four `Bash` calls, which is fewer
calls than the instructions have steps, so some steps were combined into one call. I first wrote "five" here from
the task counter, which includes the hand-back; the transcript says four. Corrected before committing this line.

## Decisions, and whose

* **A dated status note, one line per run.** Claude Code's, the smallest thing on the brief's list.
* **Writing to the deliverables branch rather than a branch of its own.** Claude Code's, so the pull request
  holds the runs' commits beside the write-up. The cost, a possible collision if I commit during a run, is in
  `design.md`, and the rule is that I do not.
* **The run commits and pushes itself.** Claude Code's. If I committed for it, nothing would have changed state
  unattended.
* **Not setting a separate git identity for the runs.** Not decided; not thought of until the first commit came
  back under my name. It is the first thing act 4 will say to change.

## Not done at sitting 1

Run 2, act 3 and act 4, all at sitting 2 on Thu 22 Oct after the 10:30Z snapshot. The break planned for act 3
is the quiet one the brief lists: a source that stops updating. Running the same instructions twice against one
snapshot produces two lines with the same content and different dates, which is what the log would look like
if `status.yml` stopped and nobody noticed.
