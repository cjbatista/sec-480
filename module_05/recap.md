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

## Run 2

Pending: the second sitting, after the workflow's own 10:30Z run on Thu 22 Oct.

## What the recap cannot tell me

Traced to the two files it reads, not to how it was asked.

1. **That eight of the "17 open" Milestone_01 issues are finished.** Issues #16 to #23 carry the label `done` and close when PR #34 merges. The snapshot has no `labels` field: `status.yml` asks GitHub for `number,title,state,milestone,assignees,createdAt,closedAt` and nothing else. So the recap reports Project 1 as seventeen open items when the work is done and waiting on a merge. Same for module 3's five act issues, all labelled `done`, waiting on PR #24.
2. **That any pull request exists.** `gh issue list` does not return pull requests. The recap noticed the gaps in the numbering (10, 24, 34) and could not say what they were. They are the three PRs, and two of them are the submissions this recap is supposedly tracking.
3. **When anything is actually due.** The milestone carries a date with no time, `2026-10-22T00:00:00Z`, which is 8 pm Eastern the day before. The real deadline, 9:00 pm Thursday, lives in the issue bodies and the course files, and the snapshot has no bodies. The recap reasoned from the milestone date and concluded Milestone_02 was due "about 2 hours after the snapshot". That is wrong by 25 hours, and it is wrong because of what it was given, not because of how it read it.
4. **Whether the snapshot is current.** `taken-at.txt` says when GitHub looked. If the workflow stopped running, the recap would keep reading the same two files and keep reporting the same numbers with the same confidence, and the only tell would be a `taken-at` that stopped moving. Nothing in my instructions asks it to compare that time with now, because it has no "now".
5. **Anything about the work itself.** Which branch holds what, what is committed, what is pushed. The snapshot is issues only.

The one the lab points at is number 3. Comparing the digest against the lab I was reading: the lab says 9:00 pm, the digest says midnight UTC, and the digest cannot know it is wrong.
