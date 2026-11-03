# Project 1: what an AI builder leaves behind

**Charles Batista, SEC 480.** Tracked in issues #16 to #23 on `Milestone_01`, part of #5. Branch `project_01`.

## What this is

A pilot of my capstone, AI Web Hunter, whose question is: when you let an AI build a web app, what does it leave
behind? Here the version is small enough to read twice in a sitting. An AI builder generated a 147-line Flask
notebook app together with its own account of how the app is secured. Both are frozen, unedited, in `source/`. A
platform then reviewed the code against that account, and I took the review apart claim by claim. Separately, one
small task crosses GitHub and GitHub Actions end to end, with where it would break written down first.

The source is read, not run. Anything only a running copy could settle is under "Cannot determine from this
evidence", in every file that has one.

## Why this subject

I started with "idk". The capstone repository had only a README, so there was no code of mine to analyze. Checking a
known-vulnerable training app would have said little about what AI leaves behind, and checking my own module 3
workflow said nothing about the capstone. Generating a small app and checking the builder's claims against its
code is the capstone question at a scale that fits two weeks. `sessions/working.md` has the two alternatives that
were dropped.

## What was found, in one paragraph

The builder's description is accurate on what the code can show: nine of eleven security claims hold line by line,
one page is reachable without login but does nothing harmful, and "debug is off" is a default the file does not
override rather than a guarantee. The useful result is that five of the eleven claims are made true by the web
framework, not by the generated code, and the description presents them as things the app does. The platform's
review got the code right in every row I could check, labelled most of its outside knowledge as assumption, and
reached past the evidence twice. `analysis/finding.md` is the half-page version with every sentence tagged to a row.

## Where everything is

| File | What it is | How much to trust it |
|---|---|---|
| `definition-of-done.md` | What done meant, written before any work, 24 Sep | My own words. The first Project 1 commit |
| `project-readback.md` | The Project instructions and four read-back attempts | Attempt 4 matched on content; one line moved, one added. Pasted from the chat screen, so the two "Deciding whether" lines are the screen's |
| `output-contract.md` | The shape the analysis had to return, written before it ran, then what came back different | The contract is mine. The comparison was done by reading and counting, not by script |
| `source/` | The generated app and its description, frozen at `9c65c2f` | Unedited. A script checked the files rejoin to the builder's reply exactly |
| `analysis/analysis-session.md` | The platform's review, prompt and reply, extracted from the agent's transcript | Verbatim. Not run inside the claude.ai Project; the Project instructions were the top of the prompt instead, and the file says why |
| `analysis/critique.md` | 27 claims the review made, each with a quotation, a type and a verdict with a reason | Every quotation was checked against `source/` by the module 3 claim checker: 27 of 27 found |
| `analysis/finding.md` | The half-page finding for someone who will not read the source | Every factual sentence tagged, every tag resolves to a row, none to an `unsupported` row. Checked by script |
| `skill/SKILL.md` | The review procedure as a Skill, the question supplied at run time | Grepped for filenames, hosts, dates and the question: none |
| `skill/reuse-check.md` | The Skill run unedited on the module 2 handoff packet | Returned the shape it specifies and found the out-of-order log line. Verbatim prompt and reply inside |
| `chain/prediction.md` | Where I said the chain would break, before building it | Committed `9e71802`, before the workflow existed. Wrong about the reason, right about the step |
| `chain/chain.md` | Two runs, one red and one green, against the prediction, with a negative control | Times are GitHub's. The bot's commit `2a4c6a1` is on this branch |
| `chain/out/report.md` | What the scanner wrote back on its own | Written by `github-actions[bot]`, not by me |
| `sessions/` | My prompts verbatim, what was checked and how, what was dropped | The method. Read this to know how much of the rest to trust |

## How the work was done

Two sittings. Part 1, the source and the read-back on Thu 24 Sep 2026; Parts 2 and 3, the Skill and this README on
Wed 21 Oct 2026, four weeks late. On both days the work ran in Claude Code on my Mac at my direction, with the
platform runs that are the subject of Parts 2 and 3 handed to fresh agents with no context, so that what they saw
and what they said could be captured from their transcripts rather than retyped. `sessions/working.md` has every
prompt I gave and the order things happened in, including the two tags that pointed at `unsupported` rows until a
script caught them.

## Against the definition of done

Every line under Parts 1 to 3 in `definition-of-done.md` is met, with one qualification: the analysis ran with the
Project instructions as its prompt rather than inside the claude.ai Project, which `analysis-session.md` records.
The submission lines are met by this README, `sessions/`, and the pull request this branch is in.
