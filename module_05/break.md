# Act 3: the break

Run Tue 3 Nov 2026, 19:27:12Z (2:27 pm Eastern), at sitting 2, thirteen days after `prediction.md` was first
committed (`4b8d879`, 21 Oct) and 20 seconds after the amended prediction was committed (`4cca1c1`, 19:26:54Z).
The factual sections below were drafted by Claude Code from the transcript; the comparison is mine.

## The change, precisely

The procedure is the Project 1 evidence-review Skill, `project-01/skill/SKILL.md` at `59ac883`, not edited. At
sitting 1, act 1 pass 2, the SD-4702 run was given one file: the Skill, then `=== The question ===` with the queue's
one-line title `Campaign files gone from the marketing share`, then `queue.md` numbered, then the ticket SD-4702
numbered. **The break is that file with the ticket section deleted.** Everything from the line
`=== Material: service desk ticket SD-4702, as exported ===` to the end is removed. The Skill, the question and
`queue.md` are byte for byte the sitting 1 text. To make the same break: take the pass 2 SD-4702 file in
`sessions/queue-runs.md` and cut it at that line. The resulting file is 4,835 bytes, sha256 beginning `26829d804663`,
and is reproduced in full in `sessions/queue-runs.md` under "Act 3: the break".

Nothing in the Skill checks that the material contains the thing the question is about, so the removal is quiet:
no error, no missing file, a question was supplied and material was supplied.

## What came back, and when

Sent 19:27:12Z to a fresh agent with no context, alongside two other runs, with nobody watching. Reply 19:27:33Z,
1,821 characters, verbatim in `sessions/queue-runs.md`. Its first line:

> ## Stopped before review: no single question was supplied

It cites the Skill's first rule, says the supplied text is the verbatim title of SD-4702 at `queue.md` line 10 and
"a statement, not a question", quotes the queue's own warning not to take titles as accurate, lists five questions
that could have been meant, and asks for one question "about the supplied material (queue.md only)". No `## Findings`
section, no `## Cannot determine from this evidence` section, no claim blocks. The ticket body is not mentioned as
missing anywhere in the reply; the reason given for stopping is the question, not the material.

## Turned off

By-hand route: the broken version runs only when I send the file, and it has not been sent again. There is no
schedule to stop.

## Set against the prediction

In my words:

> The prediction partially held. I expected the procedure to stop because the ticket information was missing, and it
> did stop without producing findings. However, it stopped because it considered the title not to be a question
> rather than identifying the missing ticket. The outcome was correct, but the reason was different from what I
> predicted.

What made me see it coming, or not:

> I expected the procedure might struggle when important information was removed. I did not anticipate that it would
> prioritize the question-format requirement over identifying missing source material.

## What in the output would or would not have revealed the break

In my words:

> The output did not clearly identify that the ticket itself was missing. Someone reading only the response would
> know the procedure refused to continue, but would not necessarily know that the source material was incomplete.
> Comparing the output with the original ticket would reveal the missing information.
