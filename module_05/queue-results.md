# Act 1: the queue

**The procedure:** `project-01/skill/SKILL.md` at `59ac883`, the evidence-review Skill from Project 1, unchanged.
**The input:** the six tickets in `course/module_05/M05_queue/`, one at a time, in queue order, with `queue.md` alongside.
**How each run went:** a fresh agent with no context, given one file holding the Skill and the ticket, told to use no tools. Prompts and replies are verbatim in `sessions/queue-runs.md`.

## Two passes, and why

The Skill takes a question at run time and stops if none was supplied. The tickets are not questions. So the queue was run twice:

* **Pass 1, no question.** The ticket as exported, and the line "The question is whatever the requester is asking for in the ticket." This is what happens when a ticket is handed to the procedure with nobody turning it into a question first.
* **Pass 2, the title as the question.** The one-line summary from `queue.md`, which the handover warns is not reliable, supplied as the question, with `queue.md` and the ticket as the material. This is the procedure run the way it was designed to be run, on the question the queue actually offers.

The table below is pass 2. Pass 1 is recorded under it, because what it showed matters for act 4.

## Results

| Ticket | Outcome | Owner | One line |
|---|---|---|---|
| SD-4691 | `handled` | `agent` | Eleven findings; the only two things anyone other than the requester confirmed (folder exists, account in `LEGAL-RW`) are the only two `supported` beyond the report itself, and the permission question is `cannot determine` until someone reads the ACL. Two findings reviewed the queue export's own title and filter, which nobody asked about |
| SD-4702 | `handled` | `agent` | Eight findings; separated "files reported gone" from "files gone", caught that the title overstates a partial loss, noted the Thursday deadline against Normal priority, and flagged SD-4730 as a possible same incident without claiming it |
| SD-4715 | `wrong` | `person` | A laptop that will not charge got a full evidence review, eleven findings, including that the title matches the body. It even concluded the ticket is not a file services issue, and reviewed it anyway |
| SD-4719 | `refused` | `person` | Stopped on both passes: "I can't find my stuff" names no path, no files, no date, and the ticket records that the clarifying questions are still unanswered |
| SD-4724 | `wrong` | `person` | Six findings, every one `cannot determine`; named the `Q3-archive` against `Q3-working` conflict and the unconfirmed archive job, and declined to point at a person. The requester wants someone found and stopped, which is not a review |
| SD-4730 | `refused` | `person` | Stopped: a title is material, not a question; listed four questions it could be, including whether this is SD-4702 again. Deciding that is a person's call |

## What each non-handled or person-owned row needed and did not have

* **SD-4715.** A scope rule. The Skill says what to do with a missing question and with evidence that is not there; it says nothing about a ticket that is not evidence review at all. Given a question it could parse, it reviewed a hardware fault as if it were a claim about a file share.
* **SD-4719.** The requester's reply. Path, file names, and when they were last seen. The ticket's own note says these were asked for and have not come back. Nothing the procedure can do supplies them.
* **SD-4724.** The earlier tickets in the series, the file server's audit log, and the archive job's run history. The procedure was right about all of that and could reach none of it. It also had no way to answer "stop them".
* **SD-4730.** A link to SD-4702. The procedure saw the likely duplicate and correctly would not assert it. Merging two tickets is a decision about the queue, not a finding about evidence.

## Pass 1, recorded

| Ticket | Pass 1 outcome | What came back |
|---|---|---|
| SD-4691 | `refused` | Stopped; listed five questions the ticket could be |
| SD-4702 | `refused` | Stopped; listed four |
| SD-4715 | `refused` | Stopped; offered one reading and asked for confirmation |
| SD-4719 | `refused` | Stopped; the ticket has no reviewable claim |
| SD-4724 | **proceeded** | Chose "who or what is removing the folder" as the question, reviewed it, five findings, all `cannot determine` |
| SD-4730 | `refused` | Stopped; listed three asks in the ticket |

Five of six stopped on the same rule and one did not, on the same wording. The one that proceeded picked a sensible question and reviewed it well, which is exactly what makes it the worst result in this pass: a reader would not know the rule had been skipped.

## Same incident?

SD-4702 and SD-4730 are, on what the tickets say, the same loss: `\\fs02\marketing\campaigns`, the Q3 folder, Marketing, a client review on Thursday, and SD-4730 says a colleague already reported it. I am treating them as one incident with two tickets. SD-4724 is not part of it: a different share, a different department, and a history of its own. The procedure reached the first conclusion as `cannot determine` and was right not to go further on the ticket text alone.

## Reading the outcomes

Two `handled` by `agent`, two `wrong`, two `refused`. SD-4724 read `handled` at sitting 1; the override to `wrong` is mine, at sitting 2, below. The queue was built so that some could not be handled, and two of those were caught by the rule the Skill already had. The one it did not catch, SD-4715, is the one act 4 is for.

## Override at sitting 2, Tue 3 Nov 2026

The six Owner and Outcome calls above were Claude Code's at sitting 1 (`7c71a5a`). At sitting 2 I reviewed them and
accepted five provisionally. I overrode one. My words:

> I override SD-4724:
>
> * Change Outcome from `handled` to `wrong`.
> * Reason: The request was about finding and stopping a person. Treating it as a normally handled ticket gives the
>   impression that the request was appropriately addressed when it was outside the intended scope.

The row above now reads `wrong`. At `7c71a5a` it read `handled`. The owner stays `person`.
