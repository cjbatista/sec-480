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
  `Lab_M03` + `done`, #12 is `Lab_M03` + `in progress`.
