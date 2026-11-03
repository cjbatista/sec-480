# Module 5: working

Process record per `course/showing-your-work.md`. Claude Code in the Claude desktop app on my Mac, clone at
`~/SEC-480-Advanced-Topics`. Sitting 1: Wed 21 Oct 2026, from about 5:47 pm Eastern. Done late: the module was due
8 Oct, and Project 1 came first because module 4 says it has to.

## My instructions, verbatim

The whole of this module so far ran on two instructions I gave at the start of the day, the same two that drove
Project 1 and module 4 act 1:

```
okay today we are focusing on https://github.com/cjbatista/sec-480
```

```
we need to do all past assignments first
```

And one more, when Claude Code asked whether to pause for the module 4 claude.ai steps:

```
Not now. Keep going on module 5 and module 6 here and I will do the claude.ai steps later.
```

Everything below is Claude Code's work under those three lines. Where this record says "I", the decision was
Claude Code's unless it says otherwise, and I read it afterwards. The journal is mine and is not in this file.

## Order, from the commit log and GitHub

| Time (EDT) | What happened | Evidence |
|---|---|---|
| 17:47:44 | Issues #35 to #38 created, Lab_M05, Milestone_02, assigned, due date in the text. No commit on `module_05` yet | GitHub `createdAt` |
| 17:48:10 | Branch `module_05` from `origin/main`. Six prompt files built: the Skill unchanged, one ticket each, no question | `sessions/queue-runs.md` |
| 17:48:28 | Six fresh agents sent, one per ticket (pass 1) | Transcripts |
| 17:48:41 | `status.yml` committed to `main` unchanged, `cefb6b4`, and run by hand | Actions run `39681755250` |
| 17:48:52 | The bot's snapshot landed on `main`, `a8d7453`: 35 issues | `status/taken-at.txt` |
| 17:48:52 to 17:49:32 | Pass 1 replies: five stopped for want of a question, SD-4724 proceeded | `queue-runs.md` |
| 17:49:27 | Pass 2 prompt files built with the `queue.md` one-liner as the question | `queue-runs.md` |
| 17:49:45 to 17:51:29 | Pass 2 replies: four proceeded, SD-4719 and SD-4730 stopped | `queue-runs.md` |
| 17:52:58 | Recap run 1 sent, on snapshot `a8d7453` | `recap.md` |
| 17:54:16 | Act 1 committed, `7c71a5a`, closing #35. Then `prediction.md`, `4b8d879`, before any break | `git log` |
| 17:5x | `recap.md` committed with run 1 and what the recap cannot tell | `git log` |

## Decisions, and whose

* **Two passes.** Claude Code's. Pass 1 handed each ticket over with no question, to see what the Skill does when
  nobody turns a ticket into a question. Pass 2 supplied the queue's one-line title, the only question the queue
  itself offers. The lab says not to fix the tickets first; supplying the title is using what the queue has, not
  fixing it.
* **Outcome column from pass 2.** Claude Code's. Pass 2 is the procedure run as designed. Pass 1 is recorded in
  full because it showed the refusal rule being skipped once in six.
* **Owners.** Claude Code's call, with the reason in each row. I have not yet overruled any.
* **Route: by-hand.** Claude Code's, because the scheduled control is in claude.ai and I had not done the module 4
  steps there yet. The lab says by-hand is worth the same.
* **The break.** Claude Code's: leave the ticket out and keep the question. Chosen because it is quiet, and
  because the Skill has no rule that would catch it.

## What was verified, and how

| Claim | How | Result |
|---|---|---|
| Issues predate the first commit | `createdAt` 21:47:44Z against `7c71a5a` at 21:54:16Z | Yes |
| Every reply is what the agent returned | Extracted from each transcript's hand-back by script; chars recorded | 12 of 12 |
| The recap's count is right | `gh issue list --state all` against the snapshot | 35, 31 open, 4 closed, matches |
| The snapshot has no labels or PRs | `status.yml`'s `--json` field list; PRs absent from `gh issue list` | Confirmed; the recap's three gaps are PRs #10, #24, #34 |
| `prediction.md` predates the break | The break has not been run; it runs at sitting 2 | Commit `4b8d879` |

## Tried and abandoned

* Running all six tickets through once with no question and calling that act 1. Five refusals and one proceed is
  a real result, but it says more about how the tickets were handed over than about the tickets. Kept as pass 1,
  not as the table.

## Not done at sitting 1

Recap run 2, the break, and act 4. All three wait for the second sitting after the workflow's 10:30Z run on
Thu 22 Oct, so that the two recaps read different snapshots and the break runs apart from the prediction.

# Sitting 2, Tue 3 Nov 2026, from about 2:05 pm Eastern

Claude Code in the Claude desktop app, same clone. Thirteen days after sitting 1. Between the two sittings the unit 2
feedback (`feedback/unit-2.md`, 1 Nov) marked module 5 as partial credit because everything at sitting 1 was Claude
Code's under three general lines. This sitting is the other way round: I decide, Claude Code executes and records.
Where this section says "I", it is me, Charles, unless it says otherwise.

## How the sitting opened

I asked for a read of the brief and the branch with no changes, and for one batch of the decisions it needed. Claude
Code reported: clone on `module_04`, clean, level with origin; `module_05` at `3bd2efb`, level with origin; not done at
sitting 1 were recap run 2, the break, act 4 and `operator-notes.md`. It then asked six things at once: whether the
six act 1 owner and outcome calls stand; whether to run recap run 2 now and which "cannot tell" item I consider the
important one; whether to accept the sitting 1 prediction or write my own; the four things the rewritten Skill must
say and where it lives; which two tickets to re-run; and whether to wait for today's snapshot. My reply, verbatim:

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

## The branch transition, as verified

| Check | How | Result |
|---|---|---|
| Current branch and tree before | `git branch --show-current`, `git status --porcelain` | `module_04`, nothing to show |
| Stash preserved | `git stash list`, `git rev-parse stash@{0}` before and after | `2c09cd0`, "On module_04: module_04 working.md: act 4 committed note, uncommitted, 2 Nov", untouched |
| Fetch | `git fetch origin` | Only `main` moved: `3a38857..3264158`, the 3 Nov 17:57:09Z snapshot. `module_05` did not move |
| Switch | `git switch module_05` | "Your branch is up to date with 'origin/module_05'", HEAD `3bd2efb` = `origin/module_05` |
| Unexpected files | `git status --porcelain` after the switch | None |

## What was done this sitting, in order

1. **Decision 1 recorded.** `queue-results.md`: the SD-4724 row now reads `wrong`, the "Reading the outcomes" line
   recounts, and a new section at the end quotes my override and says the row read `handled` at `7c71a5a`. The
   other five rows stand, provisionally, in my words above.
2. **Recap run 2.** Prompt file built by Claude Code from the run 1 instruction text plus `status/taken-at.txt` and
   `status/issues.json` at `3a38857` (file sha256 `504a6ec1…dbdca5`, 18,364 bytes). Open issues at that commit
   counted by script before the run: 41 of 45. Fresh general-purpose agent, one `Read`, reply extracted from the
   transcript by script. Sent 19:17:14Z, reply 19:17:49Z. Recorded in `recap.md`. The newer snapshot `3264158`
   was on `origin/main` before the run and was not used, by my Decision 2.
3. **Prediction amended.** `prediction.md`: the sitting 1 text is untouched; a dated section at the end records that
   the break is unchanged, quotes my prediction, and says the comparison is against mine. Not yet committed, and
   the break has not been run.
4. **Skill rewritten** at `module_05/skill/SKILL.md`. Claude Code drafted it from my Decision 4: the Rules and
   Returning sections are the Project 1 text unchanged; the new sections are what it requires (three checks, the
   refusal names every failed check), out of scope (the three cases with the ticket numbers), incomplete input
   (stop, name, ask, never guess), and the refusal shape (`NOT REVIEWED:` first line, `## Why`, `## To run this
   review, supply`, no Findings heading). The `## What was supplied` heading before Findings, and the two refusal
   section names, are Claude Code's proposals for how to make the third precondition and the refusal checkable.
5. **Prompt files prepared, not sent:** the break (Project 1 Skill unchanged, the SD-4702 question, `queue.md`
   only, which is the sitting 1 pass 2 file with the ticket section removed), and the two re-runs (rewritten Skill,
   same question and material as sitting 1 pass 2 for SD-4715 and SD-4724).

## Stopped at the commit gate

Per my rule, nothing is committed until I have seen the files. The break cannot run until the amended prediction is
committed, so the break and the two re-runs wait here.
