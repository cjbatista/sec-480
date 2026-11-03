# Module 3: working

This is the process record for module 3, per `course/showing-your-work.md`. The work was done in Claude Code
in the Claude desktop app on my Windows PC, starting Wed 23 Sep 2026, with the repository cloned at
`C:\Users\kseem\sec-480`.

## Act 1: plan it first

**Order, which is what CP1 checks:**
1. The five issues were created before the `module_03` branch existed, and before any module 3 commit.
2. The branch was then created from `main` at `4eeb14f`, the merge of module 2.
3. This file is the first commit on the branch.

| Issue | Title | Created (UTC, from GitHub) | Target date I set | Labels at creation |
|---|---|---|---|---|
| #11 | M03 Act 1: plan the module as five issues | 2026-09-24T02:29:29Z | Wed 23 Sep | `Lab_M03`, `not started` |
| #12 | M03 Act 2: second system and connection check | 2026-09-24T02:29:44Z | Wed 23 Sep | `Lab_M03`, `not started` |
| #13 | M03 Act 3: prediction, chain, and comparison | 2026-09-24T02:30:02Z | Thu 24 Sep | `Lab_M03`, `not started` |
| #14 | M03 Act 4: fs02 investigation and critique | 2026-09-24T02:30:20Z | Thu 24 Sep | `Lab_M03`, `not started` |
| #15 | M03 Act 5: finding for Dana and reviewed PR | 2026-09-24T02:30:39Z | Thu 24 Sep | `Lab_M03`, `not started` |

All five have me (`cjbatista`) as assignee and are attached to `Milestone_01`, Joe's existing milestone, per his
18 Sep change note.

**State labels.** None existed in the repository, so three were created first: `not started`, `in progress`
and `done`. Each issue moves through them as the act actually starts and finishes. Each is closed by a
`Closes #N` commit reference, not by hand.

**How they were made.** Same route as module 2. I asked Claude Code, and it created them through the GitHub web
interface in the Claude app's built-in browser, using pre-filled new-issue URLs. Before each Create, it read back
the assignee, milestone and labels from the form. The claude.ai GitHub integration cannot write (module 1).

**The dates are ones I believe.** It was 10:30 pm on Wednesday when I planned this. Project 1 is due Thursday at
9:00 pm. So acts 1 and 2 are tonight, and acts 3 to 5 are Thursday, aiming for about noon so the afternoon is left
for Project 1.

**My prompt for act 1, verbatim:**

```
approved
```

That approved this plan as Claude proposed it: the three state labels, five issues with titles, one-sentence
descriptions, owner, milestone, labels, and the target dates above. Earlier message, on pushing:

```
merged, and yes, push to module_03 without asking
```

## Act 2: the second system

**My prompts, verbatim.** Claude had asked me to look at the half 1 run myself and to type my own secret for half 2.
I redirected it:

```
Finish Act 2 as quickly as possible. Verify Actions run 35947823315 and record the actual nonce, input_sha256, echoed_at_utc, and any anomaly. Then create module_03/connection/in/from-charles.txt on module_03 with a private random phrase, commit it directly to that branch, run/verify the round trip, and update the required documentation with what was actually observed. Do not modify main.
```

```
I inspected the half 1 results. They matched: nonce, SHA-256, and timestamp. Continue with half 2 and document the results.
```

**Claude produced:**
- the workflow
- the half 1 nonce file
- the half 2 phrase, through a web commit
- the sha256 comparisons
- a draft of `connection-check.md`, with every observed value copied from the run summary or the pulled echo files

Before doing both halves, Claude flagged that the lab intends me to look in half 1 and to write the secret in half 2,
and that CP4 asks for my own words. `connection-check.md` states who did what.

**What was verified, and how:**

| Claim | How it was checked | Result |
|---|---|---|
| Half 1 echo matches | Run 35947823315 summary against the local file: nonce and sha256. I also looked myself | Match |
| Half 2 echo matches | sha256 computed before sending, against `git cat-file` of the stored input, against the echoed `input_sha256` | All three `e4a7fb0f…070bc42f` |
| The echoes really came from Actions | `git log` shows `38c72a6` and `6fc56cf` authored by `github-actions[bot]`, 10 s and 8 s after the triggering commits | Confirmed |
| `main` untouched | Every commit went to `module_03`, and the web commit dialog showed "Commit directly to the module_03 branch" selected | Confirmed |

**Tried and abandoned:**
- A `workflow_dispatch` "Run workflow" button for half 2. Dropped because GitHub only offers that button for
  workflows on the default branch, and this one lives on `module_03` until the PR merges.
- The first attempt to move #11's labels. A click by screen position ticked `Lab_M03` off, and then `invalid` on,
  because the list shifted. It was caught before the picker closed, and the labels were then set by name: #11 is
  `Lab_M03` + `done`, #12 is `Lab_M03` + `in progress`. By 24 Sep, #12 showed `done` on GitHub.

## Act 3: the chain

Done Thu 24 Sep 2026 from about 10:30 am, in Claude Code in the Claude desktop app on my **Mac**
(`~/SEC-480-Advanced-Topics`), not the Windows PC. The Mac clone was synced to GitHub first.

**Order, which is what CP5 checks.** `git log` and GitHub's activity log:

| Commit | What | Pushed (UTC) |
|---|---|---|
| `cd6cfa7` | `prediction.md`, my paragraph unedited | 14:38:00Z |
| `5975ee6` | the workflow, the checker and the first request, one push | 14:39:10Z (the first attempt at 14:38:51Z was rejected) |
| `abebbb6` | the report, by `github-actions[bot]` | 14:39:22Z |

**My prompts, verbatim.** An earlier version of the first one was interrupted and replaced by this one:

```
Yes. Update the issue targets with concise notes, then start Act 3. Before doing the prediction, show me the exact Act 3 task and candidate failure points so I can make the prediction. Once I give you the prediction, execute Act 3 as quickly as possible, preserving the required commit order. Commit and push each required step automatically. After each push, report the commit SHA and continue to the next step unless you hit a genuine blocker or need a decision from me.
```

Claude then proposed the chain, broke it into seven steps, and listed one candidate failure point per step. It
did not say which one it expected. My prediction came back as the paragraph now in `prediction.md`, committed
unchanged.

**Claude produced:**
- the chain design and the candidate list
- `.github/workflows/claim-check.yml`
- `module_03/chain/claim_check.py`
- `module_03/chain/request.txt`
- a draft of `chain.md`, with every time and SHA taken from `git`, `gh` or GitHub's activity log

**What was verified, and how:**

| Claim | How it was checked | Result |
|---|---|---|
| The prediction predates the chain | Push times from GitHub's activity log | 14:38:00Z against 14:39:10Z |
| The first push did not land | `git ls-remote` after the rejection | Remote still `cd6cfa7` |
| The run came from that push | `gh run list`: event `push`, head sha | `5975ee6`, run `36014329185` |
| The report came from Actions | `git log` author of `abebbb6` | `github-actions[bot]` |
| The report is right | Rows diffed against a local run; C1's quotation found in `auth.log` with `grep -F`; four failing cells read by hand (`same line as C2`, `the 19 failure lines`, `none`, `none`) | All consistent |
| The checker can fail | Negative control on a five-row table: altered quotation, bad type, misplaced `NO EVIDENCE`, missing paths | Each failed as it should |

**Not verified:** the run's summary page. It was not opened. The report file in the repository was.

**Tried and abandoned:**
- A chain that built one timeline from the four act 4 evidence files. Dropped because it would have produced
  analysis of that evidence before `investigation.md` is committed, and CP8 needs the question first.
- The checker was run locally once, on the same input, before the push. That tested parsing and matching only,
  not either crossing. It is why the rows could be diffed afterwards.

## Act 4: the investigation

Done Thu 24 Sep 2026 from about 10:43 am, in Claude Code on my Mac.

**Order, which is what CP8 checks.** Push times from GitHub's activity log:

| Commit | What | Pushed (UTC) |
|---|---|---|
| `d20197f` | `investigation.md`: the question, treated as two | 14:45:19Z |
| (none) | analysis turns 1 to 4 with a fresh agent | 14:46:04Z to 14:52:08Z |
| `efe23d3` | `analysis-session.md`, extracted from the agent's transcript | 14:54:17Z |
| `0e06bf7` | `critique.md`, 31 rows | 14:55:41Z |
| `86a9ce8` | `chain/request.txt` pointed at the critique | 14:55:44Z |
| `0894258` | claim-check report, by `github-actions[bot]`, run `36016376420` | 14:55:54Z |

**My decisions:**
- The question, given as "Use that sentence exactly": `Who deleted the Q3-working folder, and when was it deleted?`
- Asked whether to treat it as one question or two, I chose "Two questions (Recommended)".

**My prompts, verbatim.** Both were long instructions, pasted as they were:

<details>
<summary>Act 4 instruction</summary>

```
Act 4 investigation question:
Who deleted the Q3-working folder, and when was it deleted?
Use that sentence exactly as the investigation question.
Now execute Act 4 end-to-end as quickly as possible, following the course requirements and preserving the required commit order.
Required order

1. Create `module_03/investigation.md` containing the investigation question above.
2. Commit and push it to `module_03` before creating any analysis file.
3. Read all four Module 3 evidence files required by the lab before asking the platform anything.
4. Perform the investigation using the required process.
5. Create `module_03/analysis-session.md`.
6. Create `module_03/critique.md`.
7. Make sure the analysis and critique include the required "Cannot determine" section where applicable.
8. Verify the claim/evidence requirements from Act 3 against the completed critique.
9. Update `module_03/working.md` with the actual process and results.
10. Commit the Act 4 work with the correct issue-closing message for #14.
11. Push everything to `module_03`.
12. Verify GitHub matches the local state and that the required checks/workflows completed successfully.
13. Mark issue #14 `done` once the Act 4 work is complete.

Execution rules

* Commit and push automatically as each required checkpoint is ready.
* Do not wait for permission for normal commits or pushes.
* Preserve the required chronological commit order.
* Do not rewrite history to hide or reorder work.
* Do not invent evidence or conclusions.
* If the evidence does not establish something, explicitly say Cannot determine rather than guessing.
* Use the actual timestamps, commit SHAs, issue numbers, and GitHub results rather than estimates.
* Keep the working record factual and concise.
* Do not modify `main`.
* Do not start Project 1 implementation yet.
* Do not start Act 5 until Act 4 is completely verified.
* If you encounter a genuine ambiguity that requires my judgment, stop only at that decision point and show me the exact choice. Otherwise continue automatically.

At the end, report:
ACT 4 COMPLETE

* investigation commit SHA
* analysis commit SHA
* critique commit SHA
* final Act 4 commit SHA
* pushes completed
* GitHub Actions/check results
* issue #14 status
* what the evidence established
* anything the evidence could not establish
* exact next step for Act 5
```

</details>

<details>
<summary>Continuation, sent mid-way through turn 3</summary>

```
Continue Act 4 from the exact state you're in now. Do not restart the investigation or redo completed work.
You have already:

* committed and pushed `investigation.md` as `d20197f`
* explicitly treated the ticket as two questions
* moved #14 to In Progress
* read all four evidence files
* completed Turn 1 (timeline)
* completed Turn 2 (access/deletion cross-check)
* started Turn 3

Finish the remaining Act 4 work end-to-end.
Investigation
Complete Turn 3, then run Turn 4 as planned: ask the fresh-context agent to answer the ticket directly.
Then critically compare the agent's answer against the actual four evidence files.
The two questions are:

1. Who deleted the `Q3-working` folder?
2. When was it deleted?

Do not force an answer if the evidence does not establish it. If either question cannot be established from the evidence, explicitly state Cannot determine and explain exactly why.
Pay particular attention to:

* the gap in the deletion logs
* Dana's "Monday afternoon" statement
* whether `jcontractor` could actually delete the folder
* the fact that the logged deletions identified so far concern `Q3-archive`, not `Q3-working`
* the unsupported "first logged actions since CHG-2198" claim you already identified
* any other assumptions or claims made by the investigation agent that are not directly supported by the evidence

Required files
After the investigation is complete:

1. Create `module_03/analysis-session.md`
   * Record the actual investigation turns and findings.
   * Distinguish evidence from assumptions and agent claims.
   * Preserve the investigation trail.
2. Create `module_03/critique.md`
   * Critique the agent's final answer against the evidence.
   * State what is supported.
   * State what is unsupported.
   * Include the required Cannot determine section.
   * Explicitly address both questions separately.
3. Update `module_03/working.md`
   * Record what actually happened during Act 4.
   * Include the relevant timestamps/SHAs/results.
   * Do not invent anything.

Git requirements
Commit and push automatically.
Preserve the chronological history:
`investigation.md` → investigation/analysis → `analysis-session.md` → `critique.md` → working record.
Use the correct commit message to close #14 when the Act 4 work is complete.
Push to `module_03` and verify GitHub/local state match.
Do not start Act 5 yet.
Final report
End with:
ACT 4 COMPLETE

* investigation SHA
* analysis-session SHA
* critique SHA
* final Act 4 SHA
* push status
* GitHub Actions/check status
* #14 status
* answer to "Who?"
* answer to "When?"
* what evidence supports those answers
* what remains Cannot determine
* any unsupported claims caught
* exact next step for Act 5

Continue automatically unless there is a genuine blocker requiring my judgment.
```

</details>

**How the analysis ran.**
- All four evidence files were read in full before turn 1. Claude Code had also read them during this morning's
  reconnaissance.
- The platform was one fresh agent with no prior context, and it used 0 tools. Claude Code wrote four questions
  that narrow step by step:
  1. the timeline
  2. the access record and the logged deletions
  3. the gap, Dana's account and jcontractor
  4. the answer
- `analysis-session.md` is generated from the agent's own transcript, so the prompts and replies are exact. That
  includes one labelling typo in turn 1 and the wrapper that Claude Code's messaging added to turns 2 to 4.

**Claude produced:** the four questions, `analysis-session.md`, and a draft of `critique.md`, meaning the claim
table, the verdicts and the cannot-determine section. The verdicts are Claude's drafts from the four files.
The ones that are judgment calls rather than lookups are C5, C11, C12, C20, C21 and C25. I planned to review
those before act 5.

> **Corrected Thu 24 Sep 2026.** That review did not happen before act 5. Act 5 went ahead on the verdicts as
> drafted.
> - `finding.md` relies on three of the six, with the limits the verdicts set:
>   - C11: the logging assumption, stated as unconfirmed
>   - C12: the narrower window, stated as "most likely"
>   - C20: Dana's afternoon open, "not supported" rather than ruled out
> - It does not rely on C5, C21 or C25.

**What was verified, and how:**

| Claim | How it was checked | Result |
|---|---|---|
| The question predates any analysis | Activity log push of `d20197f` against turn 1's send time | 14:45:19Z, then 14:46:04Z |
| The session is the exchange, not a summary | Extracted from the agent transcript by script; four turns found; 0 tool-use blocks | Confirmed |
| Every quotation is findable, every type valid | `claim_check.py` locally before the commit, then Actions run `36016376420` on the pushed critique | 31 of 31 pass, both times |
| Tags resolve | Every `[Cn]` in the answers and the four points matched against the table's ids | All resolve |
| Counts in the verdicts | `grep` on `fs02-audit.log`: `OBJECT_DELETE` lines, dokafor lines, LOGON/LOGOFF lines | 3 (all `Q3-archive`), 2, 2 (both jcontractor) |

**Not verified:** the Actions run summary page. The report file it wrote back was checked instead.

## Act 5: hand it on

Done Thu 24 Sep 2026 from about 11:00 am, in Claude Code on my Mac. Push times are from GitHub's activity log.

| Commit or event | What | Time (UTC) |
|---|---|---|
| `64c5a2e` | `finding.md` for Dana Okafor, `Closes #15` | pushed 15:09:10Z |
| PR #24 | `module_03` into `main`, reviewer `derp-cc` requested | opened 15:09:53Z |
| `e3c1d2f` | `journal/module-03.md` | pushed 15:37:18Z (first attempt rejected, see below) |
| `2fa38ad` | `surveys/module-03.md` | pushed 15:39:07Z |

**The finding's conclusion:**
- **Who** removed the folder cannot be determined.
- **When** is narrowed to between 8:31 am and 1:15 pm on Mon 14 Sep. Most likely it was between 8:58 am and
  1:04 pm, while file logging was off. The exact time is unknown.
- **Whether** it was deleted, rather than moved or renamed, is also unproven.

It is written for Dana, with no mention of how the analysis was done.

**My prompts, verbatim.** They were pasted as they were. The journal answers are verbatim in the journal, with
light grammar cleanup, and the survey answers are the ones I sent, entered unchanged.

<details>
<summary>Act 5 instruction</summary>

```
Proceed with Act 5 now.
Do not wait for permission for the normal commit/push work.
Act 5 — Finding and handoff
Create `module_03/finding.md` as the final half-page finding for Dana Okafor.
Requirements:

* Base every factual statement on the completed Act 4 evidence.
* Tag every factual sentence outside the `Cannot determine` section with the appropriate claim/evidence tag.
* Do not use unsupported claims C24 or C27.
* Do not turn assumptions into facts.
* Preserve the investigation's uncertainty.
* Clearly distinguish:
   * what the evidence establishes
   * what it does not establish
   * the likely time window versus the exact time
* Keep the finding concise and suitable as the final handoff from the investigation.
* Leave the investigation tool itself out of the finding.

Then:

1. Commit `finding.md` with `Closes #15`.
2. Push `module_03`.
3. Verify the push and GitHub state.
4. Open the Module 3 PR from `module_03` into `main`.
5. Add `derp-cc` as reviewer.
6. Use a clear handoff description that summarizes:
   * Act 3 chain result
   * Act 4 investigation result
   * the fact that the culprit cannot be determined from the evidence
   * the main uncertainty/gaps
   * the verification performed
7. Do not merge the PR.
8. Do not modify `main`.
9. Verify the PR, reviewer, commits, and checks after opening it.

Important
The Act 5 finding must reflect the actual evidence, not force a culprit.
The core conclusion is:

* Who: Cannot determine.
* When: Between 08:31:19 and 13:15:11 on 14 Sep 2026, with the most likely interval being the unaudited 08:58:41–13:04:12 period.
* Exact time, actor, and even whether the folder was deleted rather than moved/renamed remain unproven.

If any claim in `finding.md` cannot be supported by the existing claim table, fix the finding rather than inventing evidence.
Final report
After the PR is open, report:
ACT 5 COMPLETE

* finding commit SHA
* push confirmation
* PR number
* PR URL
* reviewer confirmation
* check/CI status
* #15 status
* final finding conclusion
* exact next step after the PR is opened

Do not merge the PR.
```

</details>

**Claude produced:**
- the draft of `finding.md`, which was cut from 539 words to 444 to keep it close to half a page
- the PR description
- the journal and survey files, built from my answers

**What was verified, and how:**

| Claim | How it was checked | Result |
|---|---|---|
| Every factual sentence in `finding.md` outside cannot-determine is tagged | Script check of each sentence | 19 sentences, all tagged |
| Every tag resolves and none is on an `unsupported` row | Script check against the `critique.md` ids and types | All resolve. C24 and C27 do not appear |
| The PR is right | `gh pr view 24`: base, head, reviewer, commits | `module_03` into `main`, `derp-cc` requested, not merged |
| The survey matches my answers | 22 filled ratings and 5 picks read back against my reply | Match |
| `main` untouched | `git ls-remote` after each push | `4eeb14f` throughout |

**What happened along the way:**
- **The journal push failed once.** The first attempt was rejected with `Internal Server Error`, the same error
  as in act 3. The unchanged retry landed as `e3c1d2f`.
- **An unexpected reviewer app.** A CodeRabbit check and summary comment appeared on PR #24. It is an app
  installed on the repository, not something set up for this module. It posted no review.

**State at the end of act 5:**
- PR #24 is open, not merged, with `derp-cc` as the requested reviewer. Its head was `2fa38ad` before this record
  was added.
- #11 to #15 are labelled `done`. They close by commit reference when PR #24 merges into `main`.
- `main` is still `4eeb14f`.
