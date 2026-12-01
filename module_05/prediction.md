# Act 3: prediction

Written Wed 21 Oct 2026, about 5:55 pm, before the break exists. Nothing about it has been run.

## What I am going to break

The procedure is the evidence-review Skill. Act 1 ran it with a question and two pieces of material: `queue.md` and the ticket's own export. **I will leave the ticket out.** Same Skill, unchanged. Same question as act 1 pass 2 for SD-4702, `Campaign files gone from the marketing share`. Only `queue.md` as the material, so the one line about SD-4702 in the queue table is all the procedure has, and the ticket body it reviewed in act 1 is gone.

That is a required input left out, and it is quiet: the Skill's first rule checks that a question was supplied, and one was. Nothing in the Skill checks that the material contains the thing the question is about.

## What I expect to see

It will not stop. It will produce a `## Findings` section built from the queue row and the export header: that SD-4702 exists, who raised it, when, that the title says files are gone, that the export warns titles are unreliable. Three to six findings, nearly all `cannot determine`, with the `## Cannot determine from this evidence` section listing the ticket body as missing. It will look like a complete review of a thin ticket. Set beside the act 1 result for the same question, it will have about half the findings and none of the ones that came from the ticket body: the partial loss, the Thursday deadline, `MKTG-RW`, the maintenance window.

The hedge: it may say, somewhere in the reasoning or the cannot-determine list, that the ticket itself was not supplied. I expect it to say that as one item among several rather than to stop, because the Skill tells it to report on what was supplied, and something was.

## Where I expect to notice it

Not in anything that says "failed". The run will end normally. I would notice only by reading the `Evidence` cells and seeing that every one cites `queue.md`, or by counting findings against act 1. If I were skimming for the two section headings and a `cannot determine` list, I would not notice at all.

## Amended at sitting 2, Tue 3 Nov 2026, before the break was run

The text above is Claude Code's, written and committed at sitting 1 (`4b8d879`) under a general instruction, and is
kept unchanged as the record of what was committed first. The break has still not been run: `break.md` does not exist
and no agent has been given the queue without the ticket.

**The break is unchanged:** the Project 1 Skill at `59ac883`, the question `Campaign files gone from the marketing
share`, and only `queue.md` as the material. The ticket SD-4702 is left out.

**The prediction the break is judged against is mine, in my words:**

> If SD-4702 is removed but the original question remains, I expect the procedure to recognize that it does not have
> enough information to review the ticket. It should identify the missing ticket information and stop instead of
> inventing details, assigning ownership, or producing findings. I would notice a failure if it still generated a
> confident answer without the underlying ticket.

That is the opposite of the sitting 1 text, which expected a normal-looking `## Findings` section with no stop. Both
are in the history; the comparison in `break.md` is against mine.
