# What I can see of a piece of work

Written Wed 21 Oct 2026, after the four issues (#30 to #33) and before anything else in `module_04/`. My own account,
not a feature list: what I, the person, can actually look at.

## Before it runs

I can see what I wrote: the instructions, the Skill file, the schedule entry with its time and frequency, and the
Project's settings screen with the instructions pasted in. I can see the files it will read, as they are right now.

What I cannot see is whether any of that will be what the run gets. The settings screen is the platform's claim
that the instructions are stored. Project 1 took four tries before a read-back matched them, and the screen looked
the same all four times. The files I can see now are not the files the run will see; they are the files as of now.

## While it runs

Nothing, really. If I am in the chat I see text arriving, and I can stop it. A scheduled run has no chat I am in.
At most there is a status word somewhere, "running" or "completed", and that word is about the run having
happened, not about what happened in it.

I cannot see what it read, what it skipped, which instruction it applied and which it dropped, or whether a step
returned empty and the next step carried on as if it had not. If it reads a stale copy of a file, that looks the
same from outside as reading the current one.

## After it runs

I can see the output: the text it wrote, or the commit it made. I can see the task's own history, with a time
beside each run. If it wrote to the repository, I can see the commit and diff it against the last one.

What I cannot see is the gap between those and what I asked for. An output that is complete and an output that is
missing a section both look finished. A time stamp the run wrote into its own output is something the run said; the
time in the task history is something the platform recorded, and the two are not the same kind of fact. The model
that ran is whatever the schedule names; if it says "Default", I cannot tell afterwards what that was.

## The short version

Before: I can see my inputs, not what will be loaded. During: a status word, not the work. After: the result, not
the distance between the result and the ask. Every check I can do is a comparison between two of those, which is
why the things to compare against have to be written down before the run.
