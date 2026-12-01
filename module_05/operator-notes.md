# Operator notes, module 5

Required because an agent, Claude Code, wrote most of the files in `module_05/`. These four sections are in my words.
Where a list of commands or files is added under my words, it is marked as Claude Code's, taken from
`sessions/working.md`.

## 1. What I asked

I asked Claude Code to evaluate the ticket queue, run the recap procedure, test how it handled missing information,
and improve the Skill based on the observed failures.

The prompts, pasted. Sitting 1, 21 Oct, three lines that drove the whole first sitting:

```
okay today we are focusing on https://github.com/cjbatista/sec-480
```

```
we need to do all past assignments first
```

```
Not now. Keep going on module 5 and module 6 here and I will do the claude.ai steps later.
```

Sitting 2, 3 Nov, after reading Claude Code's report of the branch and its batch of six questions:

```
Proceed with Module 5 using the decisions below.
Authorization and branch transition
I CONFIRM the transition from `module_04` to `module_05`.
Before switching:

1. Verify the current branch and clean working tree.
2. Preserve `stash@{0}` exactly as it is.
3. Do not apply, drop, or modify the stash.
4. Switch to `module_05`.
5. Verify that it is level with origin and that no unexpected files or commits appeared.

Do not push, merge, open PRs, or modify unrelated branches.
Decision 1 — Act 1 ownership
I accept the five recorded Owner and Outcome decisions provisionally, subject to reviewing the actual rows.
I override SD-4724:

* Change Outcome from `handled` to `wrong`.
* Reason: The request was about finding and stopping a person. Treating it as a normally handled ticket gives the impression that the request was appropriately addressed when it was outside the intended scope.

Record this as my decision, not Claude Code's.
Decision 2 — Act 2 recap run 2
Proceed with a fresh agent using exactly the same instruction text as recap run 1.
Use the November 2 snapshot currently available on origin/main.
Before running:

* Record the exact snapshot commit hash.
* Record the number of open issues.
* Ensure the run uses that same snapshot throughout.
* Do not silently substitute a newer snapshot.

For CP7, show me the exact five cannot-tell items before asking me to select the most important one. Do not invent my answer.
Decision 3 — Act 3 break
I choose to write my own prediction rather than simply accept the existing agent-authored prediction.
My prediction:
"If SD-4702 is removed but the original question remains, I expect the procedure to recognize that it does not have enough information to review the ticket. It should identify the missing ticket information and stop instead of inventing details, assigning ownership, or producing findings. I would notice a failure if it still generated a confident answer without the underlying ticket."
Record this as my prediction.
Preserve the existing committed history. If the prediction needs to be amended, make the change transparently and commit it before running the break.
Then run the break exactly as the Module 5 brief requires.
Afterward, show me the original prediction and actual output side by side. Do not write my personal comparison in break.md for me.
Decision 4 — Act 4 Skill rewrite
Create a separate Module 5 Skill at:
`module_05/skill/SKILL.md`
Do not modify the Project 1 Skill.
The rewritten Skill must enforce these requirements:
Preconditions

* Require one clear question.
* Require source material containing the evidence needed to answer that question.
* Establish what information is available before beginning.

Out of scope

* Hardware faults, including SD-4715.
* Requests to locate or stop an individual, including SD-4724.
* Deciding whether two tickets represent the same incident, including SD-4730.

Incomplete inputs

* Stop processing.
* Identify missing information by name.
* Ask for the missing material.
* Never guess, invent evidence, or fill gaps with assumptions.

Refusal format

* Begin with the fixed first line: `NOT REVIEWED:`
* Immediately explain why the request cannot be reviewed.
* Do not include a Findings section.
* Make the refusal unmistakable to someone quickly scanning the output.
* Never make an incomplete review look like a completed review.

Keep the Skill practical, explicit, and testable. Avoid unnecessary complexity.
Decision 5 — Rerun tickets
After rewriting the Skill, rerun these two tickets:

1. SD-4715 — previously classified as wrong because the procedure reviewed a hardware fault outside its intended scope.
2. SD-4724 — previously classified as handled despite being a request to find and stop a person.

Explain what changed between the original and rewritten Skill results.
Do not cherry-pick successful results or hide failures.
Decision 6 — Timing
Proceed today using the November 2 snapshot.
Do not wait for today's scheduled workflow snapshot. Record the snapshot hash so the experiment is reproducible.
Working rules

* Follow the Module 5 brief and checkpoints exactly.
* Preserve all existing work and the Module 4 stash.
* Do not touch Module 7's evidence folder or prediction.md. That work is mine alone.
* Do not push or merge anything.
* Do not claim that a checkpoint passed without evidence.
* Keep agent-authored work distinguishable from my own decisions.
* Do not fabricate operator-notes.md or my personal reflections.
* After Act 3 and Act 4, bring me the outstanding questions for operator-notes.md, break.md, and handling.md.
* Stop at the next decision gate and show the evidence before proceeding.

Begin with the branch transition and verification.
```

Then the commit approval ("I approve all three proposed commits. Proceed in the proposed order"), and the answers
that are quoted in `break.md`, `handling.md`, `recap.md` and this file. All of them are verbatim in
`sessions/working.md`.

## 2. What I checked, and how

I checked the branch and repository state, reviewed the recorded results, compared the original and rewritten Skill
outputs, and examined whether refusals were clearly identified and whether unsupported findings were produced.

The commands and files behind those checks, added by Claude Code from `sessions/working.md`:

| Claim | Source and command |
|---|---|
| The clone was on `module_04`, clean, and `module_05` was level with origin before the switch | `git branch --show-current`, `git status --porcelain`, `git rev-parse refs/heads/module_05 refs/remotes/origin/module_05` |
| The stash was not touched | `git rev-parse stash@{0}` before and after: `2c09cd0` both times |
| Recap run 2's count is right | `git show 3a38857:status/issues.json` counted by script: 45 entries, 41 `OPEN` |
| The re-runs used the committed Skill | `diff` of the Skill embedded in each prompt file against `module_05/skill/SKILL.md` at `ea3bdf0`: identical |
| The refusals are refusals | Script over each reply: first line begins `NOT REVIEWED:`, no line begins `## Findings` |
| The before results are what they were | `sessions/queue-runs.md`, pass 2 sections for SD-4715 and SD-4724, unchanged since `7c71a5a` |

## 3. What I changed or rejected

I overrode SD-4724 from handled to wrong because the request was outside the intended scope. I wrote my own
prediction for the break, accepted the two-pass approach, and approved a separate Module 5 Skill rather than
modifying the Project 1 Skill.

## 4. What I would not trust

I would not automatically trust a refusal as proof that the Skill correctly identified the problem. The break stopped
because the title was not phrased as a question, not because it recognized the missing ticket. A single run also
cannot establish that the refusal behavior is consistent.
