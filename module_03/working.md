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
