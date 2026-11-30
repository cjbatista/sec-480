# Handover: SEC 480 M4 evidence review

For whoever inherits this, which is me, later. One page, four questions. Question 1 was drafted by Claude Code from the
records in `schedule.md` and `sessions/`; questions 2 to 4 are mine.

## 1. What this runs, on what schedule, and what it is for

A claude.ai scheduled task named **SEC 480 M4 evidence review**, bound to the Project **SEC 480 P1 review**
(id `01a19c65-5423-760d-8901-c82529ec4b82`). Each run opens a fresh chat in that Project with model **Opus 5.5** and
permissions **Auto** ("Runs without asking") and sends this one message:

```
/evidence-review The question: does the code in app.py do what description.md says about security? The material: app.py and description.md in this Project's knowledge.
```

`/evidence-review` is a Skill saved on this account from Project 1 (`project-01/skill/SKILL.md`). It checks each
security claim in `description.md` against `app.py`, both held in the Project's knowledge, and returns one finding per
claim in six fields with a conclusion from a fixed list: `supported`, `not supported`, `cannot determine`.

Schedule: **Hourly**. It is **paused** since 2 Nov 2026, 10:47 AM EST, after one run (10:29 AM EST, due 9:41 AM).
Paused means it exists but does not fire; the switch on its page (`claude.ai/scheduled-task/trig_016kGHvdymrMDTQnCL7M7JXe`)
re-enables it. Deleting it also stops it and removes the history.

What it is for: the Module 4 lab, Act 3. The point was to have a review run once with nobody watching and then write down
what could and could not be told from the result. It has done that. It is not for anything else, and nobody reads its
output as it lands.

## 2. What it relies on being true

The automation depends on the Project, its knowledge files, the saved Skill, the selected model, and the scheduled
task remaining available and correctly configured. It also depends on the platform successfully running the scheduled
task. Today's run was 48 minutes late, which showed that scheduling cannot be assumed to happen exactly on time.

*(My words, 2 Nov 2026.)*

## 3. How somebody would know it had stopped working

I would check the scheduled task's History page and look for successful runs. Notifications can tell me when a run
finishes, but they do not necessarily tell me when a scheduled run never starts. Nobody is automatically monitoring
missed runs, so a failure could go unnoticed unless someone checks the task history.

*(My words, 2 Nov 2026.)*

## 4. What I would change first

I would first add a way to detect missed scheduled runs and notify someone when a task does not execute within its
expected time window. This would make failures easier to identify instead of relying on someone to manually inspect
the task history.

*(My words, 2 Nov 2026.)*
