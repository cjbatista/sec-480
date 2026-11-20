# SEC 480: Advanced AI Practicum

## Final project slides

Slide content from the session. Speaker commentary is not included.

### 1. Final project

Proving Ground.

### 2. Where we've been → where it lands in the final

| Where we've been | Where it lands in the final |
|---|---|
| Module 7: the crew plan | You plan your own crew: four or more roles |
| Module 8: a Skill, a subagent, a hook | Five or more Skills, and subagents inside the crew |
| Module 9: two checks, seen failing first | Two checks of your own, seen failing first |
| Projects 2 and 3: the scheduled run | One scheduled task doing real work for your topic |
| Modules 2 to 6: issues and milestones by asking | One Skill that runs your project management |
| What you do | Nothing here is new. You are putting it together |

### 3. What this project is for

* **You pick the problem.** No Whitlock, no tickets handed to you.
* One working crew, on your topic, that someone else could clone and run.
* You show it running, show its checks failing and passing, and explain every part.
* The topic is yours. The shape is the same for everyone.
**What you do:** start thinking about a topic now.

### 4. Words this project uses

| Word | What it means here |
|---|---|
| Topic | The problem your crew works on. Yours, technical or personal, approved before you build |
| Scope card | Five lines that say how big your project is. Everyone fills in the same five |
| Role | One job in the crew: one thing it reads, one thing it hands off to the next role |
| Check | A script that only reads, prints PASS or FAIL, exits 0 or 1 |
| Board | A GitHub Projects board (a Kanban): one card per issue |
| What you do | Use this slide as your reference whenever a word is new to you |

### 5. The project in one picture

Four acts, nineteen checks, 35 points.

**What you do:** follow the arrows. This is the order you work in.

1. **Topic**: interview, scope card, approval
2. **Plan**: PM Skill, milestones, issues
3. **Build**: Skills, crew, checks, schedule
4. **Prove**: write-up, pull request, video

### 6. The dates

| When | What |
|---|---|
| Fri 20 Nov, in class | The brief. Start the interview |
| Sun 22 Nov, 9:00 pm | Your scope card is on the topic issue |
| Mon 23 Nov | I reply on the issue: approved, or what to change |
| Fri 4 Dec, in class | Check-in: your plan, two Skills, two roles, one check failing |
| Tue 8 Dec, 9:00 pm | Everything is in your repository |
| What you do | Put all three dates in your calendar today |

### 7. Using AI on this project

| Allowed | Not allowed |
|---|---|
| Claude interviews you and builds your Skills, subagents, checks and code | Claude writing topic.md or answers.md |
| Claude runs the crew and your project management in GitHub | Issues typed by hand and passed off as made by your Skill |
| Claude drafts any file not named on the right | A video in an AI voice, or anyone's voice but yours |
| The crew and the scheduled run are AI, by design | A check or run output typed by hand; data or systems you do not own |
| Grade effect | Using AI as allowed costs nothing. A file you must write yourself, written by Claude, scores as missing |

### 8. What the checker reads

| The checker looks at | So what you do is |
|---|---|
| The order of your commits | Interview, then topic.md, then build. Fail before pass |
| Issues, labels, assignees, milestones | Let your Skill make them, and log them |
| Files your tables point at | Every proof and every Hands off file must exist |
| Days you committed on | Work on at least five different days |
| The video against the repository | Say what is true of your own work |
| What you do | Work one step at a time, over the whole window |

### 9. Act 1 · Topic

The problem: no topic yet, and a topic that is too big sinks the project.

**What you do:** get interviewed, fill in the scope card, get it approved.

1. **Act 1 · Topic**: 3 pts **(this act)**
2. **Act 2 · Plan**: 5 pts
3. **Act 3 · Build**: 13 pts
4. **Act 4 · Prove**: 14 pts

### 10. The rules that keep every project the same size

* **One kind of input, one output.** Logs in, a report out.
* **One full run finishes in under 15 minutes.**
* **Data you own, public data, or data you made up.** No system you do not own or run.
* **Nothing illegal.** No real passwords or personal data in the repository.
* **It does not have to be technical.** Card collection, movie library, capstone, logs: it is all data.
**What you do:** pick the topic to fit the box, not the box to fit the topic.

### 11. What a topic can be

| Kind | For example |
|---|---|
| Personal | Inventory a Magic: The Gathering collection; index your movie or game library |
| Personal | Turn a season of team stats or a year of workouts into a weekly report |
| Technical | Sort a week of logs from your own VM; triage sample phishing emails |
| Capstone | Turn your sources into a tracked reading and test plan |
| What you do | Find a pile of data you care about and a problem you have with it |

### 12. The interview and the scope card

* Copy `course/final/topic-interview/` into `.claude/skills/` and type `/topic-interview`.
* It asks at least eight questions, one at a time, and saves them with your answers.
* Then **you** fill in five lines: Topic, Input, Output, Crew, Not doing.
* Reply with them on the issue **Final project: topic needs approval**.
* **Due Sunday 22 November, 9:00 pm.** I reply Monday.
**What you do:** run the interview this weekend and post your card.

### 13. Act 2 · Plan

The problem: two and a half weeks, a holiday in the middle, nobody tracking the work.

**What you do:** build one Skill that runs your project management, and let it plan.

1. **Act 1 · Topic**: 3 pts
2. **Act 2 · Plan**: 5 pts **(this act)**
3. **Act 3 · Build**: 13 pts
4. **Act 4 · Prove**: 14 pts

### 14. The project-management Skill

* It makes **milestones** with due dates, and **issues** with a label, an assignee and a milestone.
* Every issue it makes ends with `Made by the <skill name> skill`.
* It logs what it did in `proving-ground/pm/plan-log.md`, with issue numbers.
* When work is done, you ask it to update or close the issue. No clicking by hand.
* **Minimum plan:** two milestones, eight issues, three labels.
**What you do:** build it first. It is the first of your five Skills.

### 15. The board

* A GitHub Projects board on your own account, three or more columns, linked to your repository.
* Turn on the board's **Auto-add** workflow so new issues land on it by themselves.
* Write `proving-ground/pm/board.md`: its name, its columns, how it was made, how issues reach it.
* The board stays private. I do not need to see it.
**What you do:** make the board, link it, write it down.

### 16. Act 3 · Build

The problem: a plan is not a working crew.

**What you do:** build it one issue at a time, one branch at a time.

1. **Act 1 · Topic**: 3 pts
2. **Act 2 · Plan**: 5 pts
3. **Act 3 · Build**: 13 pts **(this act)**
4. **Act 4 · Prove**: 14 pts

### 17. How you work in this act

One loop, repeated for every piece of work.

**What you do:** never commit build work straight to `final`.

1. **Issue**: made by your Skill
2. **Branch**: off final
3. **Pull request**: says Closes #N
4. **Merge**: into final

### 18. The minimums

| Piece | The minimum |
|---|---|
| Skills | Five or more, each used, each with a proof in proving-ground/skills.md |
| Crew | Four or more roles in proving-ground/crew.md; two are subagents; one does quality control |
| Checks | Two, read-only, PASS or FAIL. Each seen failing before it passes: four commits |
| Scheduled task | One run that does real work and pushes proving-ground/status.md by itself |
| Connectors | Google Drive and GitHub, both doing real work, written up in proving-ground/connectors.md |
| What you do | Build the smallest thing that meets each row, then make it better |

### 19. Act 4 · Prove

The problem: a repository full of files does not show that you understand them.

**What you do:** write it up, open the pull request, record yourself showing it.

1. **Act 1 · Topic**: 3 pts
2. **Act 2 · Plan**: 5 pts
3. **Act 3 · Build**: 13 pts
4. **Act 4 · Prove**: 14 pts **(this act)**

### 20. The video: 6 to 10 minutes, your screen, your voice

| Part | What you show, in this order |
|---|---|
| 1 | Your topic and who it is for, in under a minute |
| 2 | The crew running, live, start to finish. Name each role |
| 3 | One check failing on a broken copy, then passing, live |
| 4 | Your project-management Skill making or updating an issue, live |
| 5 | The scheduled run's commit in GitHub |
| 6 | One thing you would change, and why |
| What you do | Write the start time of each part in proving-ground/video.md |

### 21. What each act produced

Your topic, your crew, and proof that it works.

**What you do:** check your repository has all four by Tuesday 8 December, 9:00 pm.

1. **Act 1 · Topic**: an approved scope card
2. **Act 2 · Plan**: a PM Skill, milestones, issues
3. **Act 3 · Build**: 5 Skills, 4 roles, 2 checks, a scheduled run
4. **Act 4 · Prove**: answers.md, a pull request, a video
