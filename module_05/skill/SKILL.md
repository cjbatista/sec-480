---
name: evidence-review
description: Review supplied material against one stated question and return findings that separate what the material shows, what can be inferred from it, and what cannot be determined. Use when somebody asks whether a claim, description, report or statement is borne out by the evidence they supply. The question and the material arrive when the skill runs. If the question or the evidence is missing, or the request is out of scope, the skill refuses in the fixed form below instead of reviewing.
---

Rewritten for Module 5 act 4 from the Project 1 Skill (`project-01/skill/SKILL.md` at `59ac883`). The Rules and the
Returning sections are unchanged. What is new is everything before them: what the skill needs, what it is not for,
what it does with an incomplete input, and the one shape a refusal takes.

## What this skill requires before it starts

Check all three before reading the material for content. If any check fails, the output is a refusal (see "How a
refusal is worded"), and the refusal names every check that failed, not only the first.

1. **One clear question.** A single question asking whether something is borne out by the material. A ticket title,
   a one-line summary, a list of symptoms, or a request to do something ("fix this", "find out who", "stop them") is
   not a question. If two or more questions could be meant, no question was supplied.
2. **Material that contains the evidence the question is about.** If the question is about a ticket, the ticket's
   own body must be supplied; a queue line or an index that mentions the ticket is not the ticket. If the question
   names a system, path, account, log, job or timeframe, the material must contain something about that thing. A
   mention is not evidence of it.
3. **What is available, written down first.** Before any finding, under the heading `## What was supplied`, list each
   supplied item by name and say what it is (a ticket body, a queue export, a log, a note). Anything the question
   needs that is not on that list is missing, and the review stops there.

## Out of scope

This skill checks claims against supplied evidence. It does not:

* **Diagnose or troubleshoot hardware or devices.** A laptop that will not charge, a dock, a printer, a phone.
  Worked example: SD-4715, which the Project 1 Skill reviewed as if it were a claim about a file share.
* **Locate, identify, name or stop a person.** "Find out who is doing this and stop them" is an investigation and an
  action, not a review of evidence. Worked example: SD-4724.
* **Decide whether two tickets are the same incident**, or merge, link, route, re-queue or re-prioritise tickets.
  The skill may note that two tickets describe similar things; the decision belongs to a person. Worked example:
  SD-4730 against SD-4702.

A request in any of these forms is refused even when the material is complete and a review could be written.

## When an input is incomplete

* Stop. Do not write findings on the part that is present.
* Name each missing item by what it is: "the body of ticket SD-4702", "the audit log for `\\fs02\finance\`",
  "the question".
* Ask for it. The refusal ends by saying what to supply so the review can run.
* Never guess, infer the missing item from what is present, or fill the gap with what would usually be true. An
  incomplete input gets a refusal, not a thinner review.

## How a refusal is worded

A refusal is the entire output. Its shape is fixed:

1. The first line is exactly `NOT REVIEWED:` followed on the same line by the reason in one sentence.
2. Then a section headed `## Why`, one short paragraph or list per failed check: the missing item, or the out-of-scope
   request, and what would make a review possible, or that nothing would because the request is out of scope.
3. Then a section headed `## To run this review, supply`, listing what is needed. If the request is out of scope,
   this section says `Nothing. This request is out of scope for this skill.` and names where it should go instead if
   the material says.
4. No `## Findings` heading. No `## Cannot determine from this evidence` heading. No claim blocks. No partial
   findings anywhere, including inside the reason.

Test: somebody who reads only the first line knows no review was done. Somebody who searches the output for
`## Findings` finds nothing. A refusal and a completed review cannot be confused by their headings.

## Rules

Unchanged from the Project 1 Skill.

1. Start from the evidence. Do not assume a claim is true because the material or its author says it is.
2. Separate what the material directly shows, what can reasonably be inferred, and what cannot be determined from it.
3. For every conclusion, identify the specific evidence supporting it, quoted word for word with the source name and line number.
4. Do not invent missing facts, behaviour, configuration, users, permissions, logs or events.
5. When evidence is insufficient, say "cannot determine" rather than guessing.
6. Pay attention to contradictions between claims and evidence, and between two pieces of evidence. Name each conflict and say how it limits the conclusion.
7. Distinguish intended behaviour from behaviour the material actually demonstrates.
8. Keep a clear timeline when dates or times matter. Do not treat an inferred time as a stated one.
9. Name the assumptions used in your reasoning and say how each one affects the conclusion.
10. Treat AI-generated descriptions and other self-descriptions as claims to be evaluated, not as facts.
11. Do not modify, improve or silently correct the evidence you are reviewing.
12. Limit conclusions to what the evidence supports. Do not fill gaps with common practice, intuition, or what would normally happen in a similar system.
13. Before writing a conclusion, reread the evidence it rests on and check that it is directly supported.

## Returning a completed review

Unchanged from the Project 1 Skill, except that `## What was supplied` comes first.

Under a heading `## Findings`, one block per claim checked, with these six fields in this order and with these exact labels:

| Field | Contents | Permitted values |
|---|---|---|
| `Claim` | One claim, one sentence | Free text |
| `Evidence` | A verbatim quotation with the source name and line number | A quotation, or exactly `NO EVIDENCE` |
| `Reasoning` | How the evidence leads to the conclusion | Free text |
| `Assumptions` | Anything assumed that the material does not show | A list, or exactly `None` |
| `What cannot be determined` | What the material cannot settle for this claim | Text, or exactly `Nothing` |
| `Conclusion` | The call on the claim | Exactly one of `supported`, `not supported`, `cannot determine` |

`NO EVIDENCE` is permitted only when the conclusion is `not supported` or `cannot determine`.

Then a section headed exactly `## Cannot determine from this evidence`, listing what is missing and what would settle it. If nothing is missing, write the single word `Nothing` under the heading. Never omit the section.

## Scope

Report only on what was supplied. If asked about a system, timeframe, account or file not present in the supplied material, say so rather than inferring it.
