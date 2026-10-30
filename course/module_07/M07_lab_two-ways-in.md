<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# Two ways in

**Assigned:** Friday 30 October. **Due:** Thursday 5 November, 9:00 pm. One week, the same as
every module. **Milestone:** `Milestone_03`. **Branch:** `module_07`.

## The situation

Late Wednesday afternoon, the day before a filing deadline. A team suddenly cannot save to their
shared X:\ drive. Files open. Every save says access denied.

![One late Wednesday afternoon: saves fail, ticket opened, files pulled, Whitlock's question, deadline tomorrow](M07_story_timeline.png)

Opening still works because reading a file and writing to it are separate permissions: the team
can still read, but every save is a write, and that is what is refused.

A. Whitlock runs the service desk. She has pulled what she could find: the user's ticket, the
change tickets IT filed that day, the file server's audit log, and a stretch of the
infrastructure chat channel. She needs to know what happened, and what to do, before people
leave for the day.

She has also had enough of afternoons like this one. Her desk gets a dozen tickets a week that
look like it, and every one of them starts the same way: somebody reads four files by hand and
builds a timeline. Her question to you, once this one is closed:

> **"Could AI take the first pass on these?"**

That question is unit 3. Over the next three modules you build the service desk's first AI
crew: a small team of AI steps, each with one job (each job is a **role**), each handing its
work to the next. Module 8
builds it. Module 9 hardens it. Project 3 runs it for a week, and then on tickets you have not seen.

This module is the scouting trip. You work the incident yourself, two different ways, and you
end the week with two things for Whitlock: the finding for this ticket, and a plan for the crew.

## Where you've been, where this goes

| From | What you learned there | Where it shows up this week |
|---|---|---|
| Module 3 | Check every claim against a source before you repeat it | Acts 2 and 3: every AI claim gets a file and a line |
| Module 5 | The Owner column: each step is owned by an agent or a person, never "the system" | Act 4: every step of the crew plan has an owner and a mode |
| Module 6 | Write the standard before the output exists | Act 1: your prediction is sealed before any AI sees the evidence |
| Project 2 | Something that runs while you are away needs a record of what it did | Act 4: where the state lives at every handoff |
| **Module 8** | **You build the crew** | **Your `crew-plan.md` is the blueprint. Module 8 starts from it** |

## Why two ways in

The way you work with AI changes what it can see, and what it can see changes what it says.

| | In a chat | On the files |
|---|---|---|
| What the AI has | Only what you paste | Your evidence directory, directly |
| Where the information lives | In the conversation | In the files in your repository |
| What happens when you leave something out | It guesses, and does not say it guessed | It can go and look |
| What it can check | Nothing outside the conversation | Its own claims, against the files |
| What survives when you close the tab | Nothing you did not copy out | Everything it wrote to the repository |

"On the files" means Claude Code on the web, working in your repository. A claude.ai Project
with your evidence files added also counts.

Each way in is a **mode**. The crew plan in act 4 uses the same word: `chat`, `on-the-files`,
or `person` for a step a human does.

You run the same incident both ways. The point is not which one wins. The point is to see where
the state lives in each, because a crew is nothing but a series of handoffs, and a handoff is
the moment state either moves or quietly does not.

## Your evidence is your own

Every student gets a different server, different people, a different timeline and different
numbers. Your evidence directory is:

```
course/module_07/evidence/<your GitHub username>/
```

Five files: `README.md`, `ticket.md`, `change-tickets.csv`, `audit.log`, `chat-excerpt.md`.
Start with `README.md`. Its **Who's who** table says which names are people and which are
programs. Read it carefully. Not everything that sounds like a program is one, and not
everything that looks guilty is.

Your answers have to match your files. Compare methods with classmates as much as you like.
Comparing answers will not help, because yours is a different incident.

## AI is a tool here, not a stand-in

Use AI tools after act 1, as tools for the task. Acts 2 and 3 require you to save AI answers
exactly as they came back. What does not count is pasting in place of doing the work: an answer
that misses what the act asks for, such as a one-line paste where the act wants a checked table,
scores as missing work.

What a pasted answer also cannot produce is the proof. Every check below looks at something only
you hold: your own server and change number, the line numbers in your own audit log, and the
**order of your commits**. The order is how you show that you predicted before you were told,
and checked before you concluded. A single commit at the end cannot show any of that.

## How this lab works

**Four acts, 16 points.** Each act says what it produces and how you know it worked.

**Eleven checks, CP1 to CP11.** Each one names what it looks at and what it is worth. The
points in each act add up to that act's weight.

| Act | What it is | Checks | Points |
|---|---|---|---|
| 1 | Read it yourself first | CP1 to CP3 | 4 |
| 2 | First way in: a chat | CP4, CP5 | 2 |
| 3 | Second way in: on the files | CP6 to CP9 | 7 |
| 4 | The finding and the crew plan | CP10, CP11 | 3 |

**Where AI output goes.** Every answer an AI gives you that you are asked to save goes under
`module_07/ai/`, committed exactly as it came back. Your own work goes directly in
`module_07/`. Keeping the two apart is what lets anyone see which is which.

### Save points, in this order

```mermaid
flowchart LR
  A["Save 1<br/>prediction.md"] --> B["Save 2<br/>ai/chat-output.md"]
  B --> C["Save 3<br/>chat-check.md"]
  C --> D["Save 4<br/>ai/files-output.md"]
  D --> E["Save 5<br/>files-checks.md + comparison.md"]
  E --> F["Save 6<br/>finding.md + crew-plan.md"]
```

Each save point is its own commit. Commit, then move on. Do not fold two save points into one
commit, and do not edit an `ai/` file after you commit it. If you need to annotate an AI
answer, do it in your own file.

---

## Act 1: read it yourself first (4 points)

> **No AI in act 1. None.** No chat, no Claude Code, no assistant in your editor, no AI summary
> of the files. Read them yourself. AI starts in act 2, after your review is committed.

You are writing down what you think before anything can tell you.

**Why this way:** once you have read an AI answer you cannot un-read it. Your review, committed
before any AI output exists in your repository, is the only proof of what you worked out
yourself. The issues show you planned, and the commit time shows the order.

### Set up first

```bash
git switch -c module_07
mkdir -p module_07/ai
```

Four issues in GitHub, one per act, each with a title, one sentence saying what it covers, you
as the owner, and a date you believe. Attach each one to `Milestone_03`. They go in before the
first commit of real work. Your act 1 issue's description starts with this line, word for word:

```
No AI in this act.
```

### Then read your evidence

All five files. It takes about ten minutes. Read the audit log line by line: it has lines for
other servers in it too, because real logs do. Note which lines are about your team's share and
which are not.

### Then write the prediction

`module_07/prediction.md`, three parts:

1. **Who or what you think caused it**, and the one line in your evidence that makes you think
   so, written as `file:line`, for example `audit.log:6`.
2. **One thing that could make you wrong:** the fact that, if it turned up, would prove your
   answer wrong. Naming it keeps you checking instead of defending.
3. **Your timeline, by hand.** Every event in your files that touches your team's shared X:\
   drive, in time order, one line each, with the time and the `file:line` it came from. Leave
   out the lines about other servers. This timeline matters twice: in acts 2 and 3 you check every
   AI claim against it, and act 4 builds the crew plan on it.

A timeline line looks like this:

```
- 14:32  audit.log:3   something read the share (event 4663)
```

**Save point 1:** commit `prediction.md` before you open any AI tool for this module.

> **CP1 (1 point).** Four issues in GitHub, each with an owner and a date, attached to
> `Milestone_03`, created before the first commit of real work.
>
> **CP2 (1 point).** `prediction.md` names a cause and the `file:line` behind it, and its commit
> comes before every file in `module_07/ai/`.
>
> **CP3 (2 points).** The timeline lists every event in your files that touches your team's
> share, with times and `file:line` sources that match your own evidence, and draws on at least
> three of the four evidence files.

**You know it worked when** `git log --oneline` shows `prediction.md` in a commit of its own, and
`module_07/ai/` is still empty.

**Produces:** `module_07/prediction.md`, four issues, a branch.

---

## Act 2: first way in, a chat (2 points)

Open a claude.ai chat, without a Project. Paste in your evidence files and ask the service desk's
question: **what stopped the team from saving, and what should we do about it?** Ask it however
you like, but ask it once before you start steering.

**Save point 2:** paste that first answer, unedited, into `module_07/ai/chat-output.md` and commit
it.

Now check it, claim by claim, in `module_07/chat-check.md`:

| Claim the chat made | Your evidence (`file:line`) | Right, wrong, or not shown |
|---|---|---|
| The change happened at 14:40 | `audit.log:5` | Right |

"Not shown" is a real verdict. It means the claim may be true but nothing in your files says so.
AI answers are full of those, and they are the ones that sound most confident.

Then steer it. Correct what it got wrong. Underneath the table, record what you told it and what
changed in its next answer. If you paste the later answers anywhere, they go in `module_07/ai/`
too.

**Save point 3:** commit `chat-check.md`.

> **CP4 (1 point).** `ai/chat-output.md` is committed once, unedited, after `prediction.md` and
> before `chat-check.md`.
>
> **CP5 (1 point).** `chat-check.md` takes every claim in the first answer, gives each a
> `file:line` from your own evidence or marks it not shown, and records at least one correction
> you made and what happened after it.

**You know it worked when** you can point to one sentence in the chat's answer that your files do
not support, and say which file you checked.

**Produces:** `module_07/ai/chat-output.md`, `module_07/chat-check.md`.

---

## Act 3: second way in, on the files (7 points)

The largest act. Now do it where the files live: Claude Code on the web, in your repository on
the `module_07` branch. If you cannot use Claude Code, a claude.ai Project with your five
evidence files added counts as this mode.

Same question. **Do not paste act 2's answer in.** The point is to see what this mode does on its
own, with the files in front of it.

**Save point 4:** commit the first answer, unedited, as `module_07/ai/files-output.md`. If Claude
Code writes it for you, read it before you commit it, and do not change it.

### Check its claims with bash

This time you check with commands, not just your eyes. In `module_07/files-checks.md`, for at least
two of the claims either mode made, write the bash command that tests it and paste the output
underneath. Run the commands yourself in the Claude Code terminal, or ask Claude Code to run
them and copy what came back.

```bash
cd course/module_07/evidence/<your GitHub username>
grep -n WRITE_DAC audit.log
grep -n "<your share path>" audit.log | wc -l
```

`grep -n` prints line numbers, which is where your `file:line` references come from. One command
per claim is enough. A command that proves a claim wrong is worth as much as one that proves it
right.

### The thing that looks guilty

Somewhere in your evidence, something touches the share minutes before the trouble starts and
looks like the obvious suspect. AI tools, in either mode, often blame it. Find it, and decide
with the evidence whether it did it. Two things to look at: **which event number** it produced
in the audit log, and **what changed** after it ran. Put that check in `files-checks.md` too.

### Then compare the two modes

`module_07/comparison.md`, three short parts, each under its own heading:

1. **What each mode got right and wrong**, side by side, checked against your files.
2. **Where the state lived.** What did each mode have in front of it? What did it remember between
   messages? What did you have to hand it again? Name one thing one mode could see that the other
   could not.
3. **Which you would use next time for this kind of ticket, and why.**

**Save point 5:** commit `files-checks.md` and `comparison.md`, after `ai/files-output.md`.

> **CP6 (1 point).** `ai/files-output.md` is committed once, unedited, after `chat-check.md` and
> before `comparison.md`.
>
> **CP7 (2 points).** `files-checks.md` holds at least two bash commands that read your evidence files,
> each with its real output, and the output shows your own details: your server, your admin's
> login, your change number.
>
> **CP8 (2 points).** You have named the thing that looks guilty and ruled it out with a specific
> detail from your files, such as its event number or its time against the change, not a general
> statement. Act 4's finding carries this forward.
>
> **CP9 (2 points).** `comparison.md` answers all three parts with specifics from your own run,
> including one concrete thing about where the state lived.

**You know it worked when** you could delete both AI answers and still defend every line of your
timeline from `files-checks.md` alone.

**Produces:** `module_07/ai/files-output.md`, `module_07/files-checks.md`, `module_07/comparison.md`.

---

## Act 4: the finding and the crew plan (3 points)

One memo to Whitlock, in two files. She will not read the logs. She will act on what you write.

### Part one: the finding

`module_07/finding.md`. Two of its lines start with these exact labels, word for word. These are
the **two labelled lines**: Whitlock, a search, or the checker can find them without reading the
whole memo.

```
Cause: <what happened: the change number, who made it, the time, and file:line>
Not the cause: <the thing that looked guilty, and the detail that rules it out>
```

Then, in plain sentences:

* **What happened**, in two or three sentences.
* **What to do now**, and who should do it.
* **A three-line message** Whitlock could paste back into the user's ticket.

### Part two: the crew plan

Now answer Whitlock's question. `module_07/crew-plan.md` is the plan for an AI crew that would
take the first pass on tickets like this one. **It is the blueprint for module 8**, where you
build it, so write it for yourself a week from now.

Build it from your own act 1 timeline. Each thing you did by hand this week is a candidate step:
gathering the files, putting events in order, checking a claim, ruling something out, writing
the reply. For each step, decide the mode, and decide what it hands to the next step.

| Step | Mode | Owner | Hands to next | State lives in |
|---|---|---|---|---|
| 1. Pull every line about the share from `audit.log`, in time order | on-the-files | agent | `timeline.md`, one event per line with `file:line` | the repository |
| 2. Check the 4670 event against the change tickets | on-the-files | agent | a verdict per event | `timeline.md` |
| 3. Approve the cause before anything reaches the user | person | you | the approved finding | `finding.md` |
| 4. Draft the ticket reply from the approved finding | chat | agent | three lines of text | the conversation, until you copy it out |

That table is an illustration, not your answer. Use your own steps, your own times and file names.
Keep the five columns and **number the steps 1, 2, 3...**: in module 8 every rule in your
`CLAUDE.md` ends with `why: crew-plan step N`, pointing at a row of this table.
**Mode** is exactly `chat` or `on-the-files`, plus `person` for the steps you keep for yourself.
Every step a person owns is a step the crew does not do, and module 5 showed why some should stay
that way.

Under the table, three short paragraphs:

1. **Where a handoff could drop work.** Pick the handoff you trust least and say what it could
   silently lose. Module 8 will test you on exactly this.
2. **What would have caught today's red herring**, the thing that looked guilty but was not. Which step, and what does it check?
3. **What you are leaving out of module 8**, and why.

The picture of a crew, so you can see what you are planning:

```mermaid
flowchart LR
  T["Ticket + evidence<br/>(repository)"] --> G["Gatherer<br/>on-the-files"]
  G -- "timeline.md" --> I["Investigator<br/>on-the-files"]
  I -- "draft finding" --> P["You<br/>approve"]
  P -- "finding.md" --> R["Reply writer<br/>chat"]
  R -- "3-line reply" --> W["Whitlock"]
```

Each arrow is a handoff, and each label is what crosses it. If you cannot name the file on an
arrow, the state is living somewhere you cannot see.

**Save point 6:** commit `finding.md` and `crew-plan.md`.

> **CP10 (1 point).** The `Cause:` line is right for your evidence: your change number, who made
> it, and the time, with the `file:line` of the permission change in your own audit log. The
> thing that looked guilty is not blamed anywhere in it.
>
> **CP11 (2 points).** `crew-plan.md` has the five-column table with a mode, an owner, a handoff and a place the
> state lives for every step; at least three numbered steps; at least two of them tied to your own
> evidence by a time, a file, a login or a number; and it says it is the plan for module 8.

**You know it worked when** Whitlock could act on `finding.md` without opening a log, and you could
start module 8 from `crew-plan.md` without rereading this lab.

**Produces:** `module_07/finding.md`, `module_07/crew-plan.md`.

---

## A worked example: a different incident

This is not anybody's submission and it is not your incident. It is a print queue that stopped,
so the shape is visible without giving away an answer.

**Prediction, timeline section.**

```
- 09:12  spooler.log:4     print-spooler restarted (event 7036)
- 09:14  change-tickets.csv:2   CHG-0001 driver update on print01
- 09:31  ticket.md:4       user reports nothing prints
```

**Chat check, two rows.**

| Claim the chat made | Evidence | Verdict |
|---|---|---|
| The spooler restart caused it | `spooler.log:4` restart, then `spooler.log:6` jobs printing at 09:13 | Wrong |
| The driver was updated at 09:14 | `change-tickets.csv:2` | Right |

**Finding, the two labelled lines.**

```
Cause: CHG-0001, driver update on print01 by the print admin at 09:14 (change-tickets.csv:2)
Not the cause: print-spooler restart at 09:12; jobs printed at 09:13 (spooler.log:6), after it
```

**Crew plan, one row.**

| Step | Mode | Owner | Hands to next | State lives in |
|---|---|---|---|---|
| List every event on print01 between 09:00 and 09:31 | on-the-files | agent | `timeline.md` | the repository |

Notice what ruled out the red herring (the spooler restart, which looked guilty but was not):
one line showing printing still worked after it.

---

## What is due

On the `module_07` branch, in a pull request. Nobody reviews the pull request: open it, say what
is in it, and you are finished.

- [ ] four issues on `Milestone_03`, before the work
- [ ] `prediction.md`, committed before anything in `ai/`
- [ ] `ai/chat-output.md`, then `chat-check.md`, in that order
- [ ] `ai/files-output.md`, then `files-checks.md` and `comparison.md`, in that order
- [ ] `finding.md` with its `Cause:` and `Not the cause:` lines
- [ ] `crew-plan.md`, the blueprint for module 8

**The journal is a separate deliverable**, due at the same time. It is in `M07_brief_journal.md`.

## When it does not work

**Your prediction was wrong.** Good. Leave it as committed and say so in the finding and in the
journal. A wrong prediction committed first is worth more than a right one written afterwards, and
CP2 credits the order, not the answer.

**You opened an AI tool before you committed the prediction.** Say so at the top of
`prediction.md` and write your own read anyway. Honesty about the order costs you less than a
history that does not add up.

**Both modes gave the same answer.** Then the comparison is about how they got there and what each
needed from you. That is still a full comparison.

**You cannot use Claude Code.** Use a claude.ai Project with the five evidence files added. It
counts as the second mode. For `files-checks.md`, run the commands in any bash terminal you have, or by hand
with `grep` on a lab machine, and paste the real output.

**You committed an AI answer and then edited it.** Leave the history as it is. Put the clean
version in a new commit with a note in `chat-check.md` saying what happened.

**Your evidence directory is missing or looks wrong.** Open an issue titled `M07 evidence` and tag
the instructor. Do not borrow a classmate's directory: it is a different incident, and it will
show.

**Something else.** Add a `help.me` file to your repository describing where you are stuck, and
push it. A response comes back in your repository, usually within a few hours.
