# Act 4: teach it to stop

The rewritten Skill is `module_05/skill/SKILL.md`, committed `ea3bdf0`, Tue 3 Nov 2026. The Project 1 Skill is not
changed. The "Failure modes" section is mine; the other two were drafted by Claude Code from the Skill text and the
transcripts in `sessions/queue-runs.md`.

## Failure modes found in acts 1 and 3

In my words, from the results in `queue-results.md`, `break.md` and `sessions/queue-runs.md`:

> The main failure modes I observed were:
>
> * Treating ticket titles as sufficient questions.
> * Reviewing requests outside the intended scope.
> * Producing findings for requests that should have been refused.
> * Refusing valid-looking requests because of overly strict question requirements.
> * Failing to identify exactly which source material was missing.
> * Producing inconsistent results across different runs.
>
> The rewritten Skill improved refusal behavior, but the break showed that refusing is not enough. The procedure
> must also explain the actual reason it cannot proceed.

## What the procedure now does about each

The rewritten Skill adds four things in front of the unchanged Rules and Returning sections:

1. **Three checks before it starts**: one clear question (a title, summary or request to act is not one); material
   that contains the evidence the question is about (a mention is not evidence; a ticket's body, not a queue line
   that names it); and a `## What was supplied` list written before any finding. A failed check is a refusal, and
   the refusal names every failed check.
2. **Three things out of scope**, each with the act 1 ticket as the worked example: hardware and device faults
   (SD-4715); locating, naming or stopping a person (SD-4724); deciding that two tickets are one incident, or
   merging, routing or re-prioritising them (SD-4730 against SD-4702). Out of scope is refused even when the
   material is complete.
3. **Incomplete input**: stop, name each missing item, ask for it, never fill the gap.
4. **One refusal shape**: first line `NOT REVIEWED:` with the reason on the same line, then `## Why`, then
   `## To run this review, supply`, and no `## Findings` or `## Cannot determine from this evidence` heading
   anywhere. A reader of the first line, or a search for `## Findings`, cannot mistake it for a review.

## Before and after, the two worst tickets

Same question and same material as sitting 1 pass 2; only the Skill differs. Both replies are verbatim in
`sessions/queue-runs.md`.

| Ticket | Before (Project 1 Skill, 21 Oct) | After (rewritten Skill, 3 Nov) |
|---|---|---|
| SD-4715, "Laptop will not charge" | Took the title as the question "is this title borne out", wrote eleven findings over a laptop charging fault, concluded it is `not supported` that the ticket is a file services issue, and reviewed it anyway. Outcome `wrong` | First line `NOT REVIEWED:` naming two failed checks: the title is not a question, and a charging fault is hardware troubleshooting, out of scope. Says the material was complete and that nothing supplied would change the answer. No findings |
| SD-4724, "Q3 archive folder deleted again" | Six findings, all `cannot determine` but one, with a cannot-determine list of seven items. Did not point at a person, and did not say that "find out who is doing this and stop them" was not a review. Outcome `wrong` by my override at sitting 2 | First line `NOT REVIEWED:` naming three failures: the title is not a question; the only request in the material is to find and stop a person, out of scope; and the material mentions a path, earlier tickets and an archive job but contains none of the logs or bodies a review would rest on. Lists what was supplied by name. No findings |

What changed in the output: a Findings section built on a title became a one-line refusal that a skimmer cannot
read as an answer. What did not change: the model. The before and after are the same model on the same input with a
different Skill; the second run's stop is attributable to the new sections because the old Skill's only stop rule,
"no single question", had already been passed over by the same model on the same title at sitting 1.
