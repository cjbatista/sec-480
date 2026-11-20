<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# Final project: Proving Ground

**Assigned:** Friday 20 November. **Topic due:** Sunday 22 November, 9:00 pm.
**Check-in:** Friday 4 December, in class. **Due:** Tuesday 8 December, 9:00 pm.
**Branch:** `final`. **Folder:** `proving-ground/`. **Points:** 35.

> **Draft, Friday 20 November.** Act 1 is final: do it now. Acts 2 to 4 show you what is coming
> and may be refined once topics are approved. The dates and the 35 points will not change.

## The situation

No Whitlock this time. No tickets handed to you. You pick the problem.

All term you built pieces for someone else's story: Skills, a crew, checks, a scheduled run, issues
and pull requests. The final asks one thing: build all of it again, for a topic of your own, and
prove it works.

### What this project is for

One working crew, on your topic, that someone else could clone and run. You show it running, you
show its checks failing and passing, and you explain every part in your own voice.

The topic is yours. The shape is the same for everyone, so every project is about the same size.

## Where this comes from

| From | Where it lands in the final |
|---|---|
| Module 7, the crew plan | You plan your own crew: four or more roles |
| Module 8, a Skill, a subagent, a hook | Five or more Skills, and subagents inside the crew |
| Module 9, two checks seen failing first | Two checks of your own, seen failing first |
| Projects 2 and 3, the scheduled run | One scheduled task that does real work for your topic |
| Modules 2 to 6, issues and milestones by asking | One Skill that runs your project management in GitHub |
| Module 3, a second system | Google Drive, doing real work, next to GitHub |

## Words this project uses

* **Topic.** The problem your crew works on. Yours, technical or personal, approved before you build.
* **Scope card.** Five lines that say how big your project is. Everyone fills in the same five.
* **Role.** One job in the crew, with one thing it reads and one thing it hands off.
* **Skill.** A written procedure in `.claude/skills/<name>/SKILL.md`.
* **Subagent.** A second Claude with its own instructions, in `.claude/agents/<name>.md`.
* **Check.** A script that only reads, prints `PASS` or `FAIL`, and exits 0 or 1.
* **Board.** A GitHub Projects board (a Kanban): columns of cards, one card per issue.

## How this project works

**Four acts, nineteen checks, CP1 to CP19, 35 points.**

| Act | What it produces | Points |
|---|---|---|
| 1 · Topic | an interview, your scope card on the topic issue, `topic.md` | 3 |
| 2 · Plan | a project-management Skill, milestones, issues, a board | 5 |
| 3 · Build | five Skills, a crew of four roles, two checks, a scheduled run, Google Drive, merged branches | 13 |
| 4 · Prove | `answers.md`, a pull request, a video in your own voice | 14 |

```mermaid
flowchart LR
  A["Act 1 · Topic<br/>interview, scope card,<br/>approval"] --> B["Act 2 · Plan<br/>PM Skill makes milestones,<br/>issues, board"]
  B --> C["Act 3 · Build<br/>5 Skills, 4 roles, 2 checks,<br/>scheduled run, Drive"]
  C --> D["Act 4 · Prove<br/>answers.md, pull request,<br/>video"]
```

### The dates

| When | What |
|---|---|
| Fri 20 Nov, in class | The brief. Start the interview |
| **Sun 22 Nov, 9:00 pm** | Your scope card is on the topic issue |
| Mon 23 Nov | I reply on the issue: approved, or what to change |
| **Fri 4 Dec, in class** | Check-in. Bring your plan, two Skills, two roles, one check failing |
| **Tue 8 Dec, 9:00 pm** | Everything is in your repository. Nothing after this |

There is no class presentation. The video in act 4 takes its place.

### Set up

```bash
git switch main && git pull
git switch -c final
mkdir -p proving-ground/{topic,pm,checks,runs,output,proof}
git push -u origin final
```

Your work goes in `proving-ground/`, on the `final` branch. Not in `course/final/`: that folder is
mine and gets overwritten. Everything goes in `proving-ground/`, except Skills (`.claude/skills/`) and subagents
(`.claude/agents/`), which go at the top of your repository.

**Two files are written in GitHub's web editor, not in Claude Code:** `proving-ground/topic.md` and
`proving-ground/answers.md`. In GitHub, switch to `final`, open `proving-ground/`, **Add file > Create new file**,
commit directly to `final`. Then `git pull`.

## Using AI on this assignment

**Allowed:** Claude interviews you, builds your Skills, subagents, checks and code, runs the crew,
runs your project management in GitHub, and drafts any file not named under Not allowed. The crew
and the scheduled run are AI, by design.
**How:** commit each step on its own, in order, across the weeks; under an `## AI use` heading in
`proving-ground/answers.md`, list the prompts that mattered and say what you changed after Claude wrote it.
**Not allowed:** Claude writing `proving-ground/topic.md` or `proving-ground/answers.md`; a video narrated by an AI
voice or read by anyone but you; issues or milestones typed by hand and passed off as made by your
Skill; a check output or a run output typed by hand; pointing your crew at a system or data you do
not own.
**Grade effect:** using AI as allowed costs nothing. A file this brief asks you to write yourself,
written by Claude instead, scores as missing work for its check. A video that is not your own
voice over your own screen scores 0 on CP16 to CP19. An output typed by hand scores as missing for
its check.

---

## Act 1: Topic (3 points)

**The problem:** you do not have a topic yet, and a topic that is too big sinks the project.
**What you do:** let Claude interview you, fill in the scope card, get it approved.

### What a topic can be

It does not have to be technical. It can be a personal project. In the end it is all data, and
this course is about using AI to handle data faster and better than you could by hand. If you have
a pile of something and a problem with it, you have a topic.

It can feed your capstone (research, testing, a tool you need) or have nothing to do with it.

Some shapes that fit:

* Inventory a Magic: The Gathering collection and flag what is missing from a deck.
* Index your movie or game library and answer "what should I watch tonight?"
* Sort a season of your team's stats, or a year of your own workouts, into a weekly report.

* Sort a week of logs from your own VM and flag what needs a person.
* Triage a folder of sample phishing emails and write up each one.
* Watch for new CVEs that touch a list of software you choose.
* Audit the configuration of a machine you run against a checklist.
* Turn your capstone sources into a tracked reading and test plan.

### The rules that keep every project the same size

1. **One kind of input, one output.** Logs in, a report out. Not three inputs and a dashboard.
2. **One full run of the crew finishes in under 15 minutes.**
3. **Data you own, public data, or data you made up.** No system you do not own or run.
4. **Nothing illegal, and no real passwords or personal data in the repository.**

### The interview

Copy `course/final/topic-interview/` into `.claude/skills/topic-interview/` and type
`/topic-interview` in Claude Code. It asks you questions one at a time, at least eight, and saves
the questions and your answers to `proving-ground/topic/interview.md`. If you have no idea at all, say so:
it will start from your capstone and what you liked this term. Commit the file as it was saved.

### The scope card, on the topic issue

Your repository has an issue titled **Final project: topic needs approval**. Reply on it with
these five lines, filled in:

```
Topic: one sentence
Input: what goes in, and where it comes from
Output: what comes out, and who would read it
Crew: four roles, a few words each
Not doing: one thing you are leaving out on purpose
```

**Due Sunday 22 November, 9:00 pm.** I reply on the same issue. If I ask for a change, reply again
with the new card. Start act 2 while you wait; do not start act 3 until it says approved.

### `topic.md`

After approval, write `proving-ground/topic.md` in **GitHub's web editor**: the approved scope card, then
three or four sentences on why this topic.

> **CP1 (1 point).** `proving-ground/topic/interview.md` has at least eight questions with your answers,
> and is committed before `topic.md`.
>
> **CP2 (1 point).** Your scope card, all five lines, is a comment on the topic issue by
> Sunday 22 November, 9:00 pm.
>
> **CP3 (1 point).** `proving-ground/topic.md` holds the approved card, was committed in GitHub's web editor
> after the approval, and before any file in act 3.

**You know it worked when** the issue says approved and you could explain your project in one
breath.

---

## Act 2: Plan (5 points)

**The problem:** two and a half weeks, a holiday in the middle, and nobody tracking the work.
**What you do:** build one Skill that runs your project management in GitHub, and let it plan.

### The project-management Skill

Build a Skill in `.claude/skills/` (name it what you like) that manages this project in GitHub
for you. When you ask it to plan, it:

* makes **milestones**, each with a due date on or before 8 December;
* makes **issues**, each with a label, an assignee (you) and a milestone;
* ends every issue body with the line `Made by the <skill name> skill`;
* adds a dated entry to `proving-ground/pm/plan-log.md`: what it made or changed, with the issue numbers.

When work is done, you ask the same Skill to update or close the issue. You do not click it by
hand. In Claude Code it works through `gh`.

**The minimum plan:** two milestones, eight issues, three different labels. This is the first of
your five Skills.

### The board

Make a GitHub Projects board for this project, on your own account, with at least three columns
(for example Todo, In progress, Done), and link it to your repository. Turn on the board's built-in
**Auto-add** workflow so new issues from your repository land on it by themselves.

If your Skill can make the board (`gh` needs the `project` scope: `gh auth refresh -s project`),
let it. If not, make the board once by hand. Either way, write `proving-ground/pm/board.md`: the board's
name, its columns, how it was made, and how issues get onto it.

The board stays private. I do not need to see it.

> **CP4 (2 points).** A project-management Skill is in `.claude/skills/`, its `SKILL.md` has a name
> and a description, and `proving-ground/pm/plan-log.md` has at least one dated entry with issue numbers
> that exist.
>
> **CP5 (2 points).** Your repository has at least two milestones with due dates and at least eight
> issues, all made after 20 November. Every one of the eight has a label, an assignee and a
> milestone, and ends with the `Made by` line.
>
> **CP6 (1 point).** `proving-ground/pm/board.md` names the board, its columns, how it was made and how
> issues reach it.

**You know it worked when** you asked once, in plain words, and the whole plan appeared in GitHub.

---

## Act 3: Build (13 points)

**The problem:** a plan is not a working crew.
**What you do:** build it one issue at a time, one branch at a time.

Do not start this act until the topic issue says approved.

### How you work in this act

For each piece of work: your Skill has an issue for it. Make a branch off `final`, do the work,
open a pull request **into `final`** whose description says `Closes #N`, and merge it. Then ask
your Skill to log it.

### Five Skills

At least five Skills in `.claude/skills/`, each with a `SKILL.md` that has a name and a
description. The project-management Skill is one. `topic-interview` is mine and is not one of the
five. Every Skill must be used by the project, not just exist.

Write `proving-ground/skills.md`:

```
| Skill | What it does | Who uses it | Proof |
|---|---|---|---|
| plan-keeper | Runs milestones and issues | me | proving-ground/pm/plan-log.md |
```

Proof is a file the Skill wrote or a commit it made.

### A crew of four roles

At least four roles. Each has one job, reads one thing and hands one thing off. **At least two roles
are subagents** in `.claude/agents/`. The others can be a Skill or a script. One role does quality
control: it runs your checks and stops the run on a `FAIL`.

Write `proving-ground/crew.md`:

```
| Role | Its one job | Built as | Reads | Hands off |
|---|---|---|---|---|
| Collector | Pulls the input into one file | Skill | Drive folder | proving-ground/output/collected.json |
```

Then run the whole crew once, start to finish. Every file in the **Hands off** column must be in
`proving-ground/output/` afterwards, written by the run.

### Two checks, seen failing first

Two scripts in `proving-ground/checks/`. Each one only reads, prints a line ending `PASS` or `FAIL`, and
exits 0 or 1. Each checks something that matters for your topic: nothing dropped, nothing leaked,
a count that must match, a format that must hold.

As in module 9, watch each one fail before it passes. Make a broken copy of the output, run the
check on it, commit the failing output. Then run it on the real output and commit the pass.

```
proving-ground/runs/check1_fail.txt   proving-ground/runs/check1_pass.txt
proving-ground/runs/check2_fail.txt   proving-ground/runs/check2_pass.txt
```

Four files, four commits, each fail before its pass. Each file ends with `exit 1` or `exit 0`.

### One scheduled task

Write `proving-ground/run-prompt.md` first and commit it. It must say:

* `Route: scheduled` or `Route: by-hand`, on a line of its own.
* `Scheduled: daily HH:MM <time zone>`, on a line of its own.
* What the run does: real work for your topic (run the crew or a part of it on new input), then
  both checks, then write `proving-ground/status.md`, then commit and push to `final`.
* What it never does.
* If a check says `FAIL`: write that in `status.md`, commit, and stop. No fixing.

Then schedule it at **claude.ai/code** (or `/schedule` in Claude Code) with the prompt
`Follow proving-ground/run-prompt.md exactly.` Let one run land. Turn the schedule off after 8 December.

**The by-hand route scores the same,** as in Projects 2 and 3. If your account will not run it,
start a brand-new session at the time in `run-prompt.md`, type only that prompt, and touch nothing
until it has pushed. Write `Route: by-hand` and say why in `answers.md`.

### Google Drive and GitHub

Two connectors, both doing real work. GitHub already is. For Google Drive, the crew reads its
input from a Drive folder or writes its output to one, through the Google Drive connector, in
whichever Claude surface your connector works in.

Write `proving-ground/connectors.md` with two headings, `## Google Drive` and `## GitHub`. Under each: what
it does for this project, and where the proof is. For Drive, put a screenshot of the file in Drive
in `proving-ground/proof/`.

If Drive will not connect on your account, put a screenshot of the failure in `proving-ground/proof/` and
say what you did instead.

> **CP7 (3 points).** Five or more Skills, each with a name and a description, and
> `proving-ground/skills.md` gives each one a proof that exists.
>
> **CP8 (3 points).** `proving-ground/crew.md` lists four or more roles with all five columns filled. At
> least two are subagent files with a name and a description. One role is quality control.
>
> **CP9 (1 point).** Every file in the Hands off column is in `proving-ground/output/`.
>
> **CP10 (2 points).** Two checks in `proving-ground/checks/`. When the checker runs each one, it changes
> no file. The four outputs in `proving-ground/runs/` end `exit 1` or `exit 0`, each in its own commit, each
> fail before its pass.
>
> **CP11 (2 points).** `run-prompt.md` has the `Route:` and `Scheduled:` lines and was committed
> before the run. A commit that writes `proving-ground/status.md` was made by the run on its own, within
> 30 minutes of the time in `run-prompt.md`.
>
> **CP12 (1 point).** `proving-ground/connectors.md` has both headings filled in, and a Drive screenshot is
> in `proving-ground/proof/`.
>
> **CP13 (1 point).** At least three branches were merged into `final` by pull request, and each
> pull request closes an issue with `Closes #N`.

**You know it worked when** a classmate could clone your repository, read `crew.md`, and run it.

---

## Act 4: Prove (14 points)

**The problem:** a repository full of files does not show that you understand them.
**What you do:** write it up, open the pull request, record yourself showing it.

### `answers.md`

In **GitHub's web editor**, five headings, in your own words:

```
## What it does
## What I built and what Claude built
## What failed
## What I would change
## AI use
```

### The pull request

Open a pull request from `final` into `main`. In its description: your topic, your roles, and the
results of your two checks. Leave it open.

### The video

Record your screen with your own voice. **6 to 10 minutes.** No slides needed. Show these six
parts, in this order:

1. Your topic and who it is for, in under a minute.
2. The crew running, live, start to finish. Name each role as it works.
3. One check failing on a broken copy, then passing on the real output, live.
4. Your project-management Skill making or updating an issue, live, and the issue in GitHub.
5. The scheduled run's commit in GitHub.
6. One thing you would change, and why.

Write `proving-ground/video.md`: where the video is, and the time each of the six parts starts.

**Where the video goes.** If the file is under 50 MB, commit it as `proving-ground/video.mp4`. If it is
bigger, GitHub will refuse it: put it in your Champlain Google Drive, share it so anyone at
Champlain with the link can view, and put the link in `proving-ground/video.md`.

> **CP14 (1 point).** Commits on `final` and its branches fall on at least five different days
> between 20 November and 8 December, and a pull request from `final` into `main` is open with
> the topic, the roles and both results.
>
> **CP15 (1 point).** `proving-ground/answers.md` has the five headings, each with something under it, and
> was committed in GitHub's web editor.
>
> **CP16 (2 points).** The video opens for me, runs 6 to 10 minutes, is your screen with your
> voice, and `proving-ground/video.md` gives a start time for all six parts.
>
> **CP17 (4 points).** Parts 2 and 3: the crew runs live with each role named, and one check is
> seen failing and then passing.
>
> **CP18 (3 points).** Parts 4 and 5: the Skill makes or updates an issue live and the issue is
> shown in GitHub, and the scheduled run's commit is shown.
>
> **CP19 (3 points).** Parts 1 and 6, and what you say matches what is in your repository.

**You know it worked when** someone who has never seen your repository could watch the video and
understand what you built, how you know it works, and what you would do next.

---

## When it does not work

* **You have no topic by Saturday night.** Run `/topic-interview` and tell it that. Then post the
  card anyway; a rough card on time beats a perfect one late.
* **`gh` cannot make a milestone or an issue.** Run `gh auth status`. Sign in again with
  `gh auth login` and try once more.
* **The board will not take issues by itself.** Open the board, **Workflows**, turn on
  **Auto-add**, and pick your repository.
* **The scheduled run did not push.** Its prompt must name the branch `final`; otherwise it pushes
  to a branch starting `claude/`. Look for one in GitHub. If nothing ran, take the by-hand route.
* **A run takes longer than 15 minutes.** Your input is too big. Cut the input, not the crew.
* **The video file is huge.** Record at a lower resolution, or use the Drive route above.
* **Stuck on anything.** Reply on the final project issue. I will see it.

## What you hand in

| File | Act |
|---|---|
| `proving-ground/topic/interview.md`, the scope card on the topic issue, `proving-ground/topic.md` | 1 |
| the project-management Skill, `proving-ground/pm/plan-log.md`, `proving-ground/pm/board.md`, milestones, issues | 2 |
| `.claude/skills/` (five or more), `.claude/agents/` (two or more), `proving-ground/skills.md`, `proving-ground/crew.md`, `proving-ground/output/` | 3 |
| `proving-ground/checks/`, `proving-ground/runs/` (four outputs), `proving-ground/run-prompt.md`, `proving-ground/status.md`, `proving-ground/connectors.md`, `proving-ground/proof/`, merged pull requests | 3 |
| `proving-ground/answers.md`, the pull request into `main`, `proving-ground/video.md` and the video | 4 |

**Due Tuesday 8 December, 9:00 pm.**

## Start here

1. Read act 1.
2. Run `/topic-interview` this weekend.
3. Reply on the issue **Final project: topic needs approval** with your five-line scope card by
   **Sunday 22 November, 9:00 pm**.
4. Watch that issue for my reply.
