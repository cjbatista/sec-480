# SEC 480: Advanced AI Practicum

## Project 3 slides

Slide content from the session. Speaker commentary is not included.

### 1. Project 3 · Unit 3

While she's away.

### 2. Where we've been → where it lands this week

| Where we've been | Where it lands this week |
|---|---|
| Module 9: two checks | They become one command, /crew-check |
| Module 8: a hook runs every time | A scheduled task runs the whole crew while nobody is there |
| Project 2: the log that said it worked | status.md, written by the run, checked by you |
| What you do | Have your module 9 checks and scrubbed export ready. You use both |

### 3. Before she leaves

![Before she leaves](../../admin/tools/art/P03/away_note.png)

### 4. What this project is for

* **The crew runs while nobody is watching.** That is the last step from module 7's "could AI take the first pass?"
* You prove it ran, what it used, and that nothing leaked or was dropped, with the checks you already built.
* Nothing new to protect. The module 9 rules still hold in every run.
**What you do:** keep module 9's two checks working. Everything this week stands on them.

### 5. Words this week

| Word | What it means here |
|---|---|
| Plugin | A small package that adds something to Claude Code. Here: one command |
| Slash command | What you type to run it: /crew-check |
| Scheduled task | Claude Code running a prompt on its own, in the cloud, at a time you set |
| Tokens | How AI work is measured. Every run uses some; your plan allows only so many |
| What you do | Come back to this slide when a word is new |

### 6. The project in one picture

Four acts, one ask each.

**What you do:** follow the arrows. This is the order you work in.

1. **One command**: /crew-check
2. **Runs without you**: a scheduled task
3. **Will it fit?**: tokens, two models
4. **One page**: status.md

### 7. Using AI on this project

| Allowed | Not allowed |
|---|---|
| Claude writes the plugin, the run prompt draft and the code that writes status.md | Editing the module 9 checks or the raw export to make a run pass |
| The crew and the scheduled run are AI, by design | Token numbers that are not from your own /usage |
| Claude helps you read /usage | Claude writing your note to Whitlock |
| Grade effect | Using AI as allowed costs nothing. A file you must write yourself, written by Claude, scores as missing |

### 8. What the checker reads

| The checker looks at | So what you do is |
|---|---|
| /crew-check on a broken copy, then on your run | Commit the failing output before the passing one |
| run-prompt.md, committed before the first scheduled run | Write the rules first, then schedule |
| The scheduled run's own commit and its time | Let the run push; do not commit its output yourself |
| status.md numbers against the run's files | Have the run write it; check it, do not type it |
| What you do | Work one step at a time |

### 9. Act 1 · One command

The problem: checking one run takes five commands.

**What you do:** package both checks as one command.

1. **Act 1 · One command**: 7 pts **(this act)**
2. **Act 2 · It runs without you**: 8 pts
3. **Act 3 · Will it fit?**: 6 pts
4. **Act 4 · One page**: 7 pts

### 10. What a plugin is

![What a plugin is](../../admin/tools/art/P03/plugin_layout.png)

### 11. /crew-check

* Make `.claude/skills/crew-check/` with `.claude-plugin/plugin.json` and `SKILL.md`.
* `SKILL.md` says: run both module 9 checks on the latest run, print three lines, change nothing.
* Three lines: tickets in and out, the password check, the nothing-dropped check. Each ends **PASS** or **FAIL**.
**What you do:** build it, then type /crew-check.

### 12. Watch it fail first

![Watch it fail first](../../admin/tools/art/P03/crew_check.png)

### 13. Act 2 · It runs without you

The problem: nobody will be at the desk.

**What you do:** write the rules, then schedule one run.

1. **Act 1 · One command**: 7 pts
2. **Act 2 · It runs without you**: 8 pts **(this act)**
3. **Act 3 · Will it fit?**: 6 pts
4. **Act 4 · One page**: 7 pts

### 14. run-prompt.md: the rules first

* What the run does: the crew on the scrubbed copy, `/crew-check`, `status.md`, then push to `project_03`.
* Never: open the raw export, edit a check, edit a finding.
* If `/crew-check` says FAIL: write that in `status.md` and stop. No fixing.
**What you do:** write it and commit it before you schedule anything.

### 15. A scheduled task

![A scheduled task](../../admin/tools/art/P03/scheduled_run.png)

### 16. Watch one run land

* Schedule it daily, at a time you will be away from the keyboard.
* When it has run: the commit is there, made by the run, at that time. `status.md` is new.
* **Turn the schedule off by Thursday**, and say so in your note.
* Account will not run it, or it wrote nothing? The **by-hand route**, as in Project 2: same marks.
**What you do:** check the run's commit; turn it off.

### 17. Act 3 · Will it fit?

The problem: every run uses tokens, and the plan allows only so many.

**What you do:** measure two models, then choose.

1. **Act 1 · One command**: 7 pts
2. **Act 2 · It runs without you**: 8 pts
3. **Act 3 · Will it fit?**: 6 pts **(this act)**
4. **Act 4 · One page**: 7 pts

### 18. Reading /usage

* Run the crew once, by hand. Then type `/usage` in Claude Code.
* The Session block lists **tokens by model**. That is your number.
* It also shows a dollar figure. On a plan, that is an estimate at list price, not a bill.
* The plan bars show how much of your allowance is used. Screenshot both.
**What you do:** run once, read /usage, screenshot it.

### 19. usage.md

| Model | Tokens, one run | Tickets | Tokens per ticket | One week, daily |
|---|---|---|---|---|
| Sonnet | 41,000 | 8 | 5,125 | 287,000 |
| Haiku | 18,000 | 8 | 2,250 | 126,000 |
| What you do | Your own numbers |  | Pick one, with a reason |  |

### 20. Will it fit, all week?

![Will it fit, all week?](../../admin/tools/art/P03/will_it_fit.png)

### 21. Act 4 · One page

The problem: she will not open five files on her phone.

**What you do:** have the run write status.md; write her a note.

1. **Act 1 · One command**: 7 pts
2. **Act 2 · It runs without you**: 8 pts
3. **Act 3 · Will it fit?**: 6 pts
4. **Act 4 · One page**: 7 pts **(this act)**

### 22. status.md

![status.md](../../admin/tools/art/P03/status_page.png)

### 23. Check the page, then write the note

* Every number on `status.md` must match the run: `handoff.json`, `findings.json`, the `/crew-check` lines.
* In **GitHub's web editor**, write `while-you-were-away.md`: what ran, what it used, what failed, and that the schedule is off.
* Then a **pull request** from `project_03`.
**What you do:** check the numbers, write the note yourself, open the pull request.

### 24. The ladder

![The ladder](../../admin/tools/art/P03/ladder_p3.png)

### 25. Project 3, on one page

|  | What you produce | Due |
|---|---|---|
| Project 3 | /crew-check, one scheduled run, usage.md, status.md, a note: one pull request | Thu 19 Nov, 9:00 pm |
| Module 9 lab | The scrubbed export and two checks this builds on | Thu 19 Nov, 9:00 pm |
| Journal 9 | journal/module-09.md (module 9's journal; Project 3 has none, as in Project 2) | Thu 19 Nov, 9:00 pm |
| Survey S03 | surveys/S03.md, after Project 3 | Thu 19 Nov, 9:00 pm |
| What you do | Finish module 9's act 3 first, then start here |  |

### 26. What each act produced

It ran without you, and you can prove it.

**What you do:** check your repository has all four.

1. **Act 1 · One command**: the /crew-check plugin, seen failing
2. **Act 2 · It runs without you**: run-prompt.md, one scheduled run
3. **Act 3 · Will it fit?**: usage.md, two models, a choice
4. **Act 4 · One page**: status.md, a note to Whitlock
