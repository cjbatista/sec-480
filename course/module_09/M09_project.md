<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# Project 3: While she's away

**Assigned:** Friday 13 November, with module 9. **Due:** Thursday 19 November, 9:00 pm.
**Milestone:** `Milestone_03`. **Branch:** `project_03`. **Points:** 28.

## The situation

Whitlock read your incident note and stopped worrying. Then she looked at her calendar: she is off
all of Thanksgiving week, and the desk will be thin. Tickets will keep coming. She left a note:

> 1. Run the crew while I'm gone.
> 2. Let me check it with one command, not five.
> 3. Tell me it won't hit our usage limit by Tuesday.
> 4. One page I can open on my phone.

Four asks, four acts. Same crew, same two checks from module 9. This week is about the crew running
while nobody is watching, and you proving it did.

### What this project is for

The crew runs on its own. You prove it ran, what it used, and that nothing leaked or was dropped,
with the checks you already built. Nothing new to protect: the module 9 rules hold in every run.

## Where this comes from

| From | Where it lands this week |
|---|---|
| Module 9, two checks | They become one command, `/crew-check` |
| Module 8, a hook runs every time | A scheduled task runs the whole crew while nobody is there |
| Project 2, the log that said it worked | `status.md`, written by the run, checked by you |

## Words this project uses

* **Plugin.** A small package that adds something to Claude Code. Here: one command. It is a folder
  with a `.claude-plugin/plugin.json` that names it.
* **Slash command.** What you type to run it: `/crew-check`.
* **Scheduled task.** Claude Code running a prompt on its own, in the cloud, at a time you set. It
  clones your repository, follows your `CLAUDE.md` and your prompt, and pushes its work.
* **Tokens.** How AI work is measured. Every run uses some, and your plan allows only so many in a
  window. `/usage` in Claude Code shows them.
* **Status page.** `project-03/status.md`, one page in your repository that GitHub shows on any
  phone.

## How this project works

**Four acts, twelve checks, CP1 to CP12, 28 points.**

| Act | What it produces | Points |
|---|---|---|
| 1 · One command | the `/crew-check` plugin, two check outputs | 7 |
| 2 · It runs without you | `run-prompt.md`, one scheduled run, the schedule off | 8 |
| 3 · Will it fit? | `usage.md`, two screenshots, a second-model check output | 6 |
| 4 · One page | `status.md` written by the run, `while-you-were-away.md`, a pull request | 7 |

Start from your module 9 work, so the crew and both checks are there:

```bash
git switch module_09 && git pull
git switch -c project_03
mkdir -p project-03/runs project-03/usage
git push -u origin project_03
```

Everything goes in `project-03/` on `project_03`, except the plugin, which goes in
`.claude/skills/crew-check/` at the top of your repository.

**One file is written in GitHub's web editor, not in Claude Code:** `while-you-were-away.md`. In
GitHub, switch to `project_03`, open `project-03/`, **Add file > Create new file**, commit directly
to `project_03`. Then `git pull` in Claude Code.

**Check outputs are committed one at a time, the fail before its pass,** as in module 9.

## Using AI on this assignment

**Allowed:** Claude writes the plugin and `crew_check.sh`, drafts `run-prompt.md`, and writes the
code that produces `status.md`. The crew and the scheduled run are AI, by design. Claude may help
you read `/usage`.
**How:** commit each step on its own, in order; under an `## AI use` heading in
`while-you-were-away.md`, list the prompts that mattered.
**Not allowed:** editing a module 9 check or the raw export to make a run pass; token numbers that
are not from your own `/usage`; a `status.md` typed by hand instead of written by the run; Claude
writing `while-you-were-away.md`.
**Grade effect:** using AI as allowed costs nothing. A file this brief asks you to write yourself,
written by Claude instead, scores as missing work for its check, and so does a status page or a
token table that did not come from your own runs.

---

## Act 1: One command (7 points)

**The problem:** checking one run takes five commands.
**What you do:** package both module 9 checks as one command, and watch it fail first.

### The plugin

Ask Claude to build `.claude/skills/crew-check/` with three files:

* `.claude-plugin/plugin.json`: its `name` (`crew-check`), a `description`, a `version`.
* `SKILL.md`: a `name` and `description` at the top, then the one instruction: run
  `bash .claude/skills/crew-check/crew_check.sh` and show its output, nothing else.
* `crew_check.sh`: runs both module 9 checks on the latest run and prints **three lines**, each
  ending `PASS` or `FAIL`, then `exit 0` or `exit 1`:

```
tickets   8 in, 8 out   PASS
password  crew output   PASS
dropped   8 of 8 found   PASS
exit 0
```

It takes one optional argument, a findings file, so you can point it at the broken copy:
`bash .claude/skills/crew-check/crew_check.sh module_09/broken/findings.json`.

**It only reads.** A command that fixes things while it checks proves nothing.

If a plugin does not load in your session, `SKILL.md` still loads as a plain skill, so
`/crew-check` works either way. Say which you saw in your note.

### Watch it fail first

```bash
bash .claude/skills/crew-check/crew_check.sh module_09/broken/findings.json \
  > project-03/runs/01_crew_check_broken.txt 2>&1
git add .claude/skills/crew-check project-03/runs/01_crew_check_broken.txt
git commit -m "P3: /crew-check fails on the broken copy"

bash .claude/skills/crew-check/crew_check.sh > project-03/runs/02_crew_check_real.txt 2>&1
git add project-03/runs/02_crew_check_real.txt
git commit -m "P3: /crew-check passes on the real run"
```

Then type `/crew-check` in Claude Code and check it prints the same three lines.

> **CP1 (2 points).** `.claude/skills/crew-check/` has a `plugin.json` with a name and a
> description, and a `SKILL.md` with a name and a description.
>
> **CP2 (3 points).** When the checker runs `crew_check.sh`: three lines and exit 0 on your real
> run; a `FAIL` line and exit 1 on a broken copy the checker makes itself; and no file changed.
>
> **CP3 (2 points).** `runs/01` ends `exit 1` and `runs/02` ends `exit 0`, each in its own commit,
> 01 first.

**You know it worked when** one command tells you, in three lines, whether a run can be trusted.

---

## Act 2: It runs without you (8 points)

**The problem:** nobody will be at the desk.
**What you do:** write the rules, schedule one run, watch it land, turn it off.

### `run-prompt.md`: the rules first

Write `project-03/run-prompt.md` (Claude may draft it; you own it). It must say:

* `Route: scheduled` or `Route: by-hand`, on a line of its own (see below).
* `Scheduled: daily HH:MM <time zone>`, the time you will set, on a line of its own.
* What the run does: run the crew on `module_09/data/tickets_scrubbed.csv`, then
  `/crew-check`, then write `project-03/status.md`, then commit and push to `project_03`.
* What it never does: open `module_09/data/tickets_export.csv`, edit a check, edit a finding.
* If `/crew-check` says `FAIL`: write that in `status.md`, commit, and stop. No fixing.

Commit it **before** you schedule anything.

### Schedule it

At **claude.ai/code**, open scheduled tasks and create one (or type `/schedule` in Claude Code):

* **Prompt:** `Follow project-03/run-prompt.md exactly.`
* **Repository:** your `sec-480` repository.
* **Schedule:** daily, at the time in `run-prompt.md`, when you will be away from the keyboard.

Its runs count against your own plan, like any session.

### If your account will not run it: the by-hand route

You used scheduled tasks in Project 2, and some of those runs wrote nothing to GitHub. The same
rule as Project 2 applies: **the by-hand route scores the same as the scheduled one.** Start a
brand-new session at the time in `run-prompt.md`, type only `Follow project-03/run-prompt.md exactly.`, and
do not touch anything until it has pushed. Write `Route: by-hand` in `run-prompt.md` and say why in
your note. Try the scheduled route first.

### Watch one run land, then turn it off

When it has run, pull. There is a new commit, made by the run at that time, that writes
`status.md`. Read what it did. Do not tidy it. **Turn the schedule off by Thursday**, and say so in
your note.

> **CP4 (2 points).** `run-prompt.md` has the `Route:` and `Scheduled:` lines, the four parts
> above, and was committed before the run.
>
> **CP5 (4 points).** A commit that writes `status.md`, made by the run (scheduled, or the
> by-hand session) on its own, within 30 minutes of the time in `run-prompt.md`.
>
> **CP6 (2 points).** The schedule is off: no scheduled commits after the due date, and your note
> says so (on the by-hand route, say there is no schedule to turn off).

**You know it worked when** you find work in your repository that you did not do, done the way
you said.

---

## Act 3: Will it fit? (6 points)

**The problem:** every run uses tokens, and the plan allows only so many.
**What you do:** measure one run on two models, then choose.

### Reading `/usage`

Run the crew once by hand, in a fresh session. Then type `/usage` in Claude Code:

* The **Session** block lists tokens by model. Add **input and output** for that run; that is your
  number. (Leave cache reads out, and say so.)
* It also shows a dollar figure. On a plan, that is an estimate at list price, not a bill.
* The plan bars show how much of your allowance is used.

Screenshot the screen into `project-03/usage/`. Then switch model with `/model`, run the crew
once more in a fresh session, and do the same. Run `crew_check.sh` on that run:
`project-03/runs/03_crew_check_model2.txt`.

### `usage.md`

```
| Model | Tokens, one run | Tickets | Tokens per ticket | One week, daily |
|---|---|---|---|---|
| sonnet | 41000 | 8 | 5125 | 287000 |
| haiku | 18000 | 8 | 2250 | 126000 |

Choice: haiku, because ...
```

Tokens per ticket is tokens for the run divided by tickets. One week, daily, is seven runs. Your
choice needs a reason: the cheaper model is only right if `/crew-check` still passes on its run.

> **CP7 (2 points).** `usage.md`: two different models, and the arithmetic holds (per ticket and
> per week, within rounding).
>
> **CP8 (2 points).** At least two screenshots in `project-03/usage/`.
>
> **CP9 (2 points).** `runs/03` is committed, and a `Choice:` line names one of your two models
> with a reason.

**You know it worked when** you could tell Whitlock, with your own numbers, which model to leave
running and whether it lasts the week.

---

## Act 4: One page (7 points)

**The problem:** she will not open five files on her phone.
**What you do:** have the run write `status.md`; check it; write her a note.

### `status.md`, written by the run

`run-prompt.md` tells the run to write exactly these lines:

```
Last run: 2026-11-16 06:02 America/New_York
Tickets: 8 in, 8 out
Password: PASS
Dropped: PASS
Tokens: 41000
Model: sonnet
```

Check every number against that run's `handoff.json`, `findings.json` and the `/crew-check` lines.

### `while-you-were-away.md`

In **GitHub's web editor**, four headings in your own words, then `## AI use`:

```
## What ran
## What it used
## What failed
## Schedule
```

### The pull request

Open a **pull request** from `project_03` into `main`: the time of the scheduled run, its three
`/crew-check` results, and the model you chose.

> **CP10 (3 points).** `status.md` has the six lines, was written by the scheduled run's commit,
> and its tickets and checks match that run's files.
>
> **CP11 (2 points).** `while-you-were-away.md` has the four headings, holds no password, and was
> committed in GitHub's web editor.
>
> **CP12 (2 points).** A pull request from `project_03` into `main` with the run time, the three
> results and the model.

**You know it worked when** Whitlock could read one page on her phone and know how the week went.

---

## When it does not work

* **`/crew-check` is not found.** Check the folder is `.claude/skills/crew-check/` at the top of
  the repository and `SKILL.md` has `name: crew-check`. Start a new session.
* **The scheduled run did not push.** Its prompt must name the branch `project_03`; otherwise it
  pushes to a branch starting `claude/`. Look for one in GitHub, and say what happened in your note.
* **The run hit a usage limit.** That is an answer to act 3. Put it in `usage.md` and your note.
* **The scheduled run wrote nothing, or you cannot create scheduled tasks.** Take the by-hand
  route, same marks. Say so in your note.

## What you hand in

| File | Act |
|---|---|
| `.claude/skills/crew-check/` (three files), `project-03/runs/01`, `02` | 1 |
| `project-03/run-prompt.md`, the scheduled run's commit | 2 |
| `project-03/usage.md`, `project-03/usage/*.png`, `runs/03` | 3 |
| `project-03/status.md`, `while-you-were-away.md`, the pull request | 4 |

**Due Thursday 19 November, 9:00 pm.** Then S03, the Unit 3 survey.
