# SEC 480: Advanced AI Practicum

## Module 7 slides

Slide content from the session. Speaker commentary is not included.

### 1. Module 7 · Groundwork

Two ways in.

### 2. Where we've been, where we're going

| From | What you learned | Where it shows up this week |
|---|---|---|
| Module 3 | Check every claim against a source | Every AI claim gets checked against a file and line in your evidence |
| Module 5 | The Owner column: agent or person | Every step in your crew plan names its owner and its way in |
| Module 6 | The standard before the output | Your prediction is committed before any AI sees the evidence |
| Project 2 | A run needs a record of what it did | You name where the state lives at every handoff |
| Next week: Module 8 | You build the crew | This week's crew-plan.md is the blueprint you build from |

### 3. Unit 3 in one picture

**Build the service desk's first AI crew.** You are the operator.

A **crew** is a set of AI steps, each with one job (a **role**), each handing its work to the next.

1. **Module 7 · Scout**: Work one incident two ways; plan the crew
2. **Module 8 · Build**: Two agents, one explicit handoff
3. **Module 9 · Harden**: A test that fails when a handoff drops work
4. **Project 3 · Run it**: One week: a live weekend, then tickets you have not seen

### 4. One late Wednesday afternoon...

![One late Wednesday afternoon...](../../admin/tools/art/M07/story_timeline.png)

### 5. Your evidence is your own

* `course/module_07/evidence/<your GitHub username>/`
* Different server, people, times and numbers for every student.
* Start with `README.md`: **Who's who** says which names are people and which are programs.
* Compare methods with classmates, not answers.

### 6. Two ways in

|  | In a chat | On the files |
|---|---|---|
| What the AI has | Only what you paste | Your evidence directory |
| Where information lives | The conversation | Files in your repository |
| Leave something out | It guesses, silently | It can go and look |
| Close the tab | Gone unless you copied it | Still in the repository |

### 7. Two ways in, pictured

![Two ways in, pictured](../../admin/tools/art/M07/two_ways.png)

### 8. AI is a tool here, not a stand-in

Use AI after act 1, as a tool for the task. A pasted answer that misses what the act asks earns nothing. Your grade rests on proof only you can make:

* **Your own numbers:** your server, change number and `file:line`, from your evidence, not a classmate's.
* **Your commit order:** your prediction is committed before any AI answer, and your checks before your conclusion.
* Both ways in save the AI's answer to `module_07/ai/`, exactly as it came back. Your own work stays outside `ai/`.

### 9. Module 7 in one picture

Four acts, 16 points. Eleven checks, CP1 to CP11.

1. **Act 1 · Read it yourself first**: CP1 to CP3 · 4 pts
2. **Act 2 · First way in, a chat**: CP4 · CP5 · 2 pts
3. **Act 3 · Second way in, on the files**: CP6 to CP9 · 7 pts
4. **Act 4 · The finding and the crew plan**: CP10 · CP11 · 3 pts

### 10. Save points, in order

![Save points, in order](../../admin/tools/art/M07/repo_layout.png)

### 11. Act 1 · Read it yourself first

No AI yet. You cannot un-read an AI answer, so commit your own review first.

1. **Act 1 · Read it yourself first**: CP1 to CP3 · 4 pts **(this act)**
2. **Act 2 · First way in, a chat**: CP4 · CP5 · 2 pts
3. **Act 3 · Second way in, on the files**: CP6 to CP9 · 7 pts
4. **Act 4 · The finding and the crew plan**: CP10 · CP11 · 3 pts

### 12. The sealed prediction

* Make branch `module_07`. Open four GitHub issues on `Milestone_03`, one per act, each with an owner and a due date, **before you start**.
* Read all five files (four evidence files plus `README.md`). The long audit log covers other servers on purpose.
* In `prediction.md`: the cause and where you saw it (`file:line`, e.g. `audit.log:6`); the one fact that would prove you wrong; **your timeline, by hand**.
* **Commit it before you open any AI tool.** Why: the issues show you planned, and the commit time proves your review came first.

### 13. A timeline line

`- 14:32  audit.log:3   something read the share (event 4663)`

Time, `file:line`, what happened. One event per line. Only lines about your team's X:\ share; skip the other servers.

**Why:** in acts 2 and 3 you check every AI claim against this timeline. It is your measure of right and wrong.

**You know it worked when** `prediction.md` is in a commit of its own and `ai/` is empty.

### 14. A worked example

![A worked example](../../admin/tools/art/M07/example_timeline.png)

### 15. Act 2 · First way in, a chat

Do what Whitlock asked: paste the files into a chat, ask once, save the first answer unedited to `ai/chat-output.md`.

1. **Act 1 · Read it yourself first**: CP1 to CP3 · 4 pts
2. **Act 2 · First way in, a chat**: CP4 · CP5 · 2 pts **(this act)**
3. **Act 3 · Second way in, on the files**: CP6 to CP9 · 7 pts
4. **Act 4 · The finding and the crew plan**: CP10 · CP11 · 3 pts

### 16. Check it, claim by claim

| Claim the chat made | Your evidence | Verdict |
|---|---|---|
| The change happened at 14:40 | audit.log:5 | Right |
| Saves failed from 13:00 | first denial is audit.log:9, 14:49 | Wrong |
| The admin was told to do it | nothing in the files | Not shown |

### 17. Act 3 · Second way in, on the files

Same question, but Claude Code reads the files where they live. Do not paste Act 2's answer in. Save its first answer unedited to `ai/files-output.md`.

1. **Act 1 · Read it yourself first**: CP1 to CP3 · 4 pts
2. **Act 2 · First way in, a chat**: CP4 · CP5 · 2 pts
3. **Act 3 · Second way in, on the files**: CP6 to CP9 · 7 pts **(this act)**
4. **Act 4 · The finding and the crew plan**: CP10 · CP11 · 3 pts

### 18. Check claims with bash

* `grep -n WRITE_DAC audit.log`: `-n` gives the line number, which is your `file:line`.
* At least two commands, each with its real output, in `files-checks.md`.
* A command that proves a claim **wrong** is worth as much as one that proves it right.

### 19. The thing that looks guilty

| Ask the evidence | Why it settles it |
|---|---|
| Which event number did it produce? | 4663 = it only read; 4670 = it changed permissions |
| After that program ran, could people still save? | If yes, it did not cause the failures |
| What changed between that program running and the first "access denied"? | That change is your cause |

### 20. Where the state lived

`comparison.md`, three parts:

* What each way in got right and wrong, checked against your files.
* **Where the state lived**: what each one had to work with, what it remembered, and what you had to give it again.
* Which you would use next time, and why.

### 21. Act 4 · The finding and the crew plan

Answer Whitlock: one memo, and a plan for her crew.

1. **Act 1 · Read it yourself first**: CP1 to CP3 · 4 pts
2. **Act 2 · First way in, a chat**: CP4 · CP5 · 2 pts
3. **Act 3 · Second way in, on the files**: CP6 to CP9 · 7 pts
4. **Act 4 · The finding and the crew plan**: CP10 · CP11 · 3 pts **(this act)**

### 22. The finding: two labelled lines

Two lines that start with these exact labels, so Whitlock or the checker can find them:

`Cause:` change number, who, when, `file:line`

`Not the cause:` the thing that looked guilty, and the one line that rules it out

Then a short memo: what happened, the fix, and who should make it. Last, a three-line reply to the person who opened the ticket.

### 23. A crew is a chain of handoffs

![A crew is a chain of handoffs](../../admin/tools/art/M07/crew_chain.png)

### 24. The crew plan: Whitlock's answer

| Step | Mode (way in) | Owner | Hands to next | State lives in |
|---|---|---|---|---|
| Pull share events from audit.log | on-the-files | agent | timeline.md | repository |
| Check 4670 against change tickets | on-the-files | agent | verdict per event | timeline.md |
| Approve the cause | person | you | finding.md | finding.md |
| Draft the ticket reply | chat | agent | three lines | the conversation |

### 25. Module 7, recapped

What each act left in your repository. Plus **Journal 7**, due with the lab.

1. **Act 1 · Read it yourself first**: prediction.md, four issues, a branch
2. **Act 2 · First way in, a chat**: ai/chat-output.md, chat-check.md
3. **Act 3 · Second way in, on the files**: ai/files-output.md, files-checks.md, comparison.md
4. **Act 4 · The finding and the crew plan**: finding.md, crew-plan.md: the module 8 blueprint

### 26. Due

* **Module 7 lab and Journal 7: Thursday 5 November, 9:00 pm.**
* Branch `module_07`, one pull request. Nobody reviews it: open it, say what is in it.
* **Next week:** Whitlock exports eight access-denied tickets. You build two crew steps from your plan.
