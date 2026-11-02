# What can be seen of a piece of work, and what must be trusted

Act 1. Rewritten Sun 2 Nov 2026 on my direction: "Use the before/during/after observations to help me document what
can be verified and what must be trusted. Do not invent personal experiences or claims." The observations below are
what this account's screens and files showed, on 24 Sep (Project 1) and 2 Nov (this module). Claude Code documented
them; the split into verifiable and trusted is the frame I asked for. The 21 Oct version of this file was Claude Code's
own words and is in the history at `1b71086`.

## Before it runs

**Can be verified by looking:**

* The instructions as I wrote them, in the repository (`project-01/project-readback.md`), and the text in the
  Project's "Set project instructions" field, which on 2 Nov was checked by length before saving.
* The files the run will read, as they are now: `app.py` and `description.md` in the Project's Context, each checked
  by checksum against the repository copy.
* The Skill, saved under a name, and the fact that typing the name in a fresh chat runs something.
* The schedule entry: name, frequency, model, which Project it is bound to.

**Must be trusted:**

* That what the settings screen shows is what the run will be given. On 24 Sep the Instructions field looked filled
  for four attempts and the first three read-backs returned nothing or a cut-off line. The screen did not change
  between attempts; the read-back did.
* That the saved Skill will be invoked. On 2 Nov the same message in two chats invoked it in one (Opus 5.5) and not
  the other (Haiku 5.5), with no setting different between them except the model.
* That the files are the files the run will see. A Context entry is a copy; the run reads the copy, not the repository.

## While it runs

**Can be verified by looking:** in an ordinary chat, the text arriving and the activity line above it ("Checking
whether the saved skill request is genuine", "Looked for files"), and a sidebar marker "Used in this session: Skills:
evidence-review" that appears when the Skill is loaded. For a scheduled run, nothing live: there is no chat open.

**Must be trusted:** everything about what it read and skipped. The activity line names a step; it does not show the
step's input or whether the step found anything. A run that reads a stale copy looks the same as one that reads a
current copy. On 2 Nov the by-name run announced "I read your message as setting the question" and proceeded past
the Skill's first rule; the only way that was visible was reading the first line of the output afterwards.

## After it runs

**Can be verified by looking:**

* The output text, in full, and whether its shape matches what the Skill specifies: six fields with the exact labels,
  conclusions from a three-word list, a section headed exactly "Cannot determine from this evidence".
* The task's own run history, with a time beside each run, recorded by the platform rather than by the run.
* The sidebar marker saying whether the Skill was used in that session.
* Any commit the run made, with its author time, and a diff against the previous one.

**Must be trusted, or cannot be told at all:**

* Whether the output is complete. A review with 13 findings and one with 26 both end with a "Cannot determine" section
  and both look finished (2 Nov, chats A and B).
* Whether a time inside the output is true. A run's statement of its own start time is something the run wrote; the
  time in the task history is something the platform recorded. Only the second is evidence.
* Which model ran, if the schedule said "Default model". The output does not say.
* Why a step produced nothing. An empty section, an absent section and a section that was never attempted read the
  same unless the procedure is written to say which.

## The short version

Before: the inputs can be read, and whether they will be loaded cannot. During: a status line, not the work. After: the
result, and the task history's clock. Every real check is a comparison between two of those, and it only works if the
thing to compare against was written down before the run. That is why act 3's comparison and choice are committed
before anything is scheduled.
