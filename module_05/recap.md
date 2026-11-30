# Act 2: the thing that runs every day

**Route:** by-hand, as `notes.md` says. The scheduled part is GitHub's: `.github/workflows/status.yml`, copied unchanged from the course folder, committed to `main` as `cefb6b4` and run once by hand from the Actions tab (run `39681755250`, 21:48:44Z to 21:48:55Z). It committed `status/issues.json` and `status/taken-at.txt` as `a8d7453` at 21:48:52Z. From 6:30 am Eastern on it runs by itself every morning.

**What I scheduled, in effect:** the recap below, run by me at separate sittings, each time on the snapshot `main` held at that moment. A fresh agent with no context, given one file: the instructions, then the two snapshot files. Nothing else. The instructions are the same text every time:

```text
Morning recap of what I owe and when.

Read status/issues.json and status/taken-at.txt below. They are a snapshot of my GitHub issues taken by a workflow; do not look anywhere else and do not use any tools.

Write a short digest, in this order:
1. When the snapshot was taken, from taken-at.txt.
2. How many issues you read, and how many of those are open.
3. What is open, grouped by milestone, with each milestone's due date.
4. What is due soonest, and what is closest to it.
5. One line on anything that looks wrong or missing in the data itself.

Keep it under 40 lines. Say nothing you did not read in the two files.
```

## Run 1: Wed 21 Oct 2026, 21:52Z (5:52 pm Eastern)

Snapshot read: `a8d7453`, taken 21:48:52Z. Sent 21:52:3xZ, reply 21:53Z. The reply, verbatim:

`````markdown
# Morning recap

**Snapshot taken:** 2026-10-21T21:48:52Z

**Issues read:** 35 total, 31 open, 4 closed (#6, #7, #8, #9, all M02 Acts).

## Open, by milestone

**Milestone_02** (due 2026-10-22T00:00:00Z), 12 open
- #38 M05 Act 4: teach it to stop
- #37 M05 Act 3: break it on purpose
- #36 M05 Act 2: the thing that runs every day
- #35 M05 Act 1: work the queue
- #33 M04 Act 4: hand it over
- #32 M04 Act 3: leave it running
- #31 M04 Act 2: give it a home
- #30 M04 Act 1: plan it
- #29 Project 2: due Thursday 22 October, 9:00 pm
- #28 Module 6: due Thursday 15 October, 9:00 pm
- #27 Module 5: due Thursday 8 October, 9:00 pm
- #26 Module 4: due Thursday 1 October, 9:00 pm

**Milestone_01** (due 2026-09-24T00:00:00Z), 17 open
- P1: #23 Submission, #22 Part 3, #21 Skill and reuse check, #20 Part 2, #19 Output contract, #18 Project instructions, #17 Source, #16 Part 1
- M03: #15 Act 5, #14 Act 4, #13 Act 3, #12 Act 2, #11 Act 1
- #5 Project 1: due Thursday 24 September, 9:00 pm
- #4 Module 3: due Thursday 17 September, 9:00 pm
- #3 Journal_01: module 1 tech journal
- #2 Review and complete module 1

**No milestone**, 2 open
- #25 Unit 1 feedback (no assignee)
- #1 Module 2: the handoff (no assignee)

## Due soonest

Milestone_02 is due 2026-10-22T00:00:00Z, about 2 hours after the snapshot, with all 12 issues open; #29 (Project 2) is the only one whose title date is still ahead (22 Oct, 9:00 pm). Nothing else is upcoming: Milestone_01 was due 2026-09-24, 27 days before the snapshot, with 17 issues still open.

## Data check

Milestone_02 dueOn is 2026-10-22T00:00:00Z but #29's title says 9:00 pm that day; Milestone_01's description covers Modules_01-03 and Journals_01-03 yet #1 (Module 2) has no milestone and only Journal_01 appears; issue numbers 10, 24 and 34 are absent from the snapshot.
`````

**Checked against the repository:** the snapshot holds 35 entries, 31 open and 4 closed, which is what `gh issue list --state all` returns. The count the recap gave is right.

## Run 2: Tue 3 Nov 2026, 19:17Z (2:17 pm Eastern)

Thirteen days after run 1, not the next morning as sitting 1 planned. Snapshot read: `3a38857`, taken
2026-11-02T20:27:18Z, 45 entries, 41 open. Chosen by me: at the fetch before the run `origin/main` had just moved to
`3264158` (the 3 Nov 17:57:09Z snapshot), and I had already said to use the 2 Nov snapshot and not to substitute a
newer one, so the prompt file was built from `3a38857` and the hash is recorded here so the run can be repeated. The
instructions were the same text as run 1, followed by the two files at that commit. Sent 19:17:14Z, reply 19:17:49Z.
The reply, verbatim, extracted from the transcript by script (2,314 characters):

`````markdown
# Morning recap

**1. Snapshot taken:** 2026-11-02T20:27:18Z (from status/taken-at.txt).

**2. Issues read:** 45. Open: 41. Closed: 4 (#6, #7, #8, #9, the M02 Acts 1 to 4, all closed 2026-09-24).

**3. Open, by milestone**

*Milestone_03 (due 2026-10-29), 1 open*
* #48 Module 7: due Thursday 5 November, 9:00 pm

*Milestone_02 (due 2026-10-22), 20 open*
* Modules: #26 Module 4 (due 1 Oct), #27 Module 5 (due 8 Oct), #28 Module 6 (due 15 Oct), #29 Project 2 (due 22 Oct)
* M04 Acts 1 to 4: #30 plan it, #31 give it a home, #32 leave it running, #33 hand it over
* M05 Acts 1 to 4: #35 work the queue, #36 the thing that runs every day, #37 break it on purpose, #38 teach it to stop
* M06 Acts 1 to 4: #39 plan at depth, #40 the standard first, #41 direct the work, #42 judge it
* P2 Acts 1 to 4: #43 design it before building it, #44 build it and leave, #45 find out how I would know, #46 handover and judgement

*Milestone_01 (due 2026-09-24), 17 open*
* #2 Review and complete module 1, #3 Journal_01, #4 Module 3 (due 17 Sep), #5 Project 1 (due 24 Sep)
* M03 Acts 1 to 5: #11 plan the module as five issues, #12 second system and connection check, #13 prediction, chain, and comparison, #14 fs02 investigation and critique, #15 finding for Dana and reviewed PR
* P1: #16 Part 1 issues and definition of done, #17 Source: generate and freeze the AI-built mini app, #18 Project instructions and verbatim read-back, #19 Output contract before any analysis output, #20 Part 2 analysis, claim table, and tagged finding, #21 Skill and reuse check, #22 Part 3 chain prediction, build, and comparison, #23 Submission: README, sessions, and reviewed PR

*No milestone, 3 open (no assignee either)*
* #1 Module 2: the handoff, #25 Unit 1 feedback, #49 Unit 2 feedback

**4. Due soonest:** #48 Module 7, Thursday 5 November 9:00 pm, is the only open item whose stated due date is still ahead of the snapshot. Closest behind it is Milestone_02's close (22 Oct) with #29 Project 2 and the other 19 Milestone_02 items; everything in Milestone_01 is further back (24 Sep).

**5. Data check:** Milestone_03 is dated 2026-10-29, a week before its only issue's 5 Nov due date, and its description says it closes at Project 3's due date but no Project 3 issue exists; issue numbers 10, 24, 34 and 47 are absent from the snapshot.
`````

**Checked against the snapshot:** `status/issues.json` at `3a38857` holds 45 entries, 41 `OPEN` and 4 `CLOSED` (#6
to #9, each `closedAt` 2026-09-24). The milestone counts are 20, 17, 1 and 3 with no milestone. The numbers absent are
10, 24, 34 and 47. The count the recap gave is right, and so is the gap list. Run 1 read 35 entries; the ten new ones
are #39 to #49, the module 6, Project 2 and module 7 issues and the unit 2 feedback issue.

## What the recap cannot tell me

Traced to the two files it reads, not to how it was asked.

1. **That eight of the "17 open" Milestone_01 issues are finished.** Issues #16 to #23 carry the label `done` and close when PR #34 merges. The snapshot has no `labels` field: `status.yml` asks GitHub for `number,title,state,milestone,assignees,createdAt,closedAt` and nothing else. So the recap reports Project 1 as seventeen open items when the work is done and waiting on a merge. Same for module 3's five act issues, all labelled `done`, waiting on PR #24.
2. **That any pull request exists.** `gh issue list` does not return pull requests. The recap noticed the gaps in the numbering (10, 24, 34) and could not say what they were. They are the three PRs, and two of them are the submissions this recap is supposedly tracking.
3. **When anything is actually due.** The milestone carries a date with no time, `2026-10-22T00:00:00Z`, which is 8 pm Eastern the day before. The real deadline, 9:00 pm Thursday, lives in the issue bodies and the course files, and the snapshot has no bodies. The recap reasoned from the milestone date and concluded Milestone_02 was due "about 2 hours after the snapshot". That is wrong by 25 hours, and it is wrong because of what it was given, not because of how it read it.
4. **Whether the snapshot is current.** `taken-at.txt` says when GitHub looked. If the workflow stopped running, the recap would keep reading the same two files and keep reporting the same numbers with the same confidence, and the only tell would be a `taken-at` that stopped moving. Nothing in my instructions asks it to compare that time with now, because it has no "now".
5. **Anything about the work itself.** Which branch holds what, what is committed, what is pushed. The snapshot is issues only.

The one the lab points at is number 3. Comparing the digest against the lab I was reading: the lab says 9:00 pm, the digest says midnight UTC, and the digest cannot know it is wrong.

## Which one matters, in my words, sitting 2

> Item 3 is the most important because the recap cannot reliably communicate actual deadlines when milestone dates
> lack time and timezone information. This could cause someone to misunderstand when work is due.
>
> I would also add that the recap cannot reliably distinguish genuinely unfinished issues from work already submitted
> through pull requests. The second run demonstrated this with four submitted PRs counted among Milestone 02's 20
> open issues.

The four are #26 (module 4, PR #51), #27 (module 5, this branch, not yet a PR), #28 (module 6, PR #47) and #29
(Project 2, PR #50); three of the four are submitted and the fourth is this module. Claude Code's count, from the
open PR list on 3 Nov.
