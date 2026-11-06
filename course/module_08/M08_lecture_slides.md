# SEC 480: Advanced AI Practicum

## Module 8 slides

Slide content from the session. Speaker commentary is not included.

### 1. Module 8 · Application

One handoff.

### 2. Where we've been → where we're going

| Where we've been | Where it lands this week |
|---|---|
| Module 7: crew-plan.md | Every CLAUDE.md line points back at a step in it |
| Module 5: the Owner column | A handoff is where ownership changes hands |
| Project 2: the log that said it worked | A receipt you can check, not a 'done' |
| Next: module 9 | Someone tries to break this crew |

### 3. Whitlock's request

"Take every open access-denied ticket in that export and tell me what is behind them. If two tickets have the same cause, say so. If they do not, say that too."

* Your copy of the export is in your evidence pack. It is yours alone.

### 4. The crew, and its one handoff

![The crew, and its one handoff](../../admin/tools/art/M08/crew_one_handoff.png)

### 5. The module in one picture

clean.py filters --> Gatherer writes handoff.json --> Investigator reads only that file --> readback.py checks the count

An **act** is a numbered section of the lab: four acts, fourteen checks.

1. **clean.py**: code, the same every run
2. **Gatherer**: writes handoff.json
3. **Investigator**: echoes the receipt
4. **readback.py**: N in = N out?

### 6. The ticket nobody notices is missing

* One of your open tickets is **"awkward"**. It is up to you to find out which.
* A crew that loses it gives no error. It reports 7 tickets and says it is finished, when there are 8.
* **Losing it costs you no points.** Noticing it and fixing it earns them, in act 3.

### 7. A crew that says it worked, or one that proves it

|  | Says it worked | Proves it worked |
|---|---|---|
| The Gatherer reports | "Done." | A receipt: 8 tickets in, their IDs, the file's fingerprint |
| The Investigator reports | "Here is a report." | The receipt repeated word for word, then 8 tickets out |
| You know nothing was lost because | It looks right | readback.py compared tickets in with tickets out |
| Who filters the data | The AI model, maybe differently each time | clean.py, the same way every time |

### 8. AI is a tool here, not a stand-in

![AI is a tool here, not a stand-in](../../admin/tools/art/M08/ai_stance.png)

### 9. Act 1 · Clean it with code, count it yourself

No agents yet. Count by hand first: later, the crew's answer is checked against your count.

1. **Act 1 · Clean it with code, count it yourself**: CP1 to CP4 · 6 pts **(this act)**
2. **Act 2 · Write the crew down**: CP5 to CP7 · 4 pts
3. **Act 3 · Run it and reconcile**: CP8 to CP11 · 9 pts
4. **Act 4 · Hand it to Whitlock**: CP12 to CP14 · 5 pts

### 10. Code filters, you count

* Commit the export exactly as it came. Do not open and re-save it.
* Write `clean.py` (Claude may write it): a short Python script that keeps only the open access-denied tickets and saves them to `tickets_clean.csv`. Comment every rule. Run it twice: the same file both times.
* **Count them yourself** in `count.md`, every ticket ID, committed before any crew runs.
* Watch for: a field with a line break, a header row that appears twice, a word spelled two ways.

### 11. Act 2 · Write the crew down

Rules go in files, because a new session only knows what is written down.

1. **Act 1 · Clean it with code, count it yourself**: CP1 to CP4 · 6 pts
2. **Act 2 · Write the crew down**: CP5 to CP7 · 4 pts **(this act)**
3. **Act 3 · Run it and reconcile**: CP8 to CP11 · 9 pts
4. **Act 4 · Hand it to Whitlock**: CP12 to CP14 · 5 pts

### 12. The four pieces, explained

* **CLAUDE.md:** a file of standing rules at the top of your repository. Every Claude Code session reads it first, so the rules survive between sessions.
* **A Skill:** a written procedure in a file. Claude loads it by itself when your request matches what it describes.
* **A subagent:** a second Claude with its own instructions and memory. It only knows what you hand it, which keeps the handoff honest.
* **A hook:** a command Claude Code runs at a set moment, every time, whether the model remembers or not.

### 13. How each piece starts

* **CLAUDE.md:** nothing to start. Claude Code reads it at the start of every session.
* **The Skill and the subagent:** ask in plain words: "gather the open tickets, then hand them to the investigator". Claude Code picks both from that.
* **The hook:** nothing to start. It fires on its own when the crew stops.
* Not loading? See "When it does not work" in the lab.

### 14. Four pieces, one job each

| Piece | Where | Its one job |
|---|---|---|
| CLAUDE.md | the top of your repository | Standing rules, each with a why |
| A Skill | .claude/skills/<name>/SKILL.md | Gatherer: clean CSV → handoff.json |
| A subagent | .claude/agents/<name>.md | Investigator: reads only the handoff |
| A hook | .claude/settings.json | Runs readback.py so the check is not optional |

### 15. Every rule has a why

Each rule in `CLAUDE.md` ends with a reason that points at a step in your module 7 crew plan:

`- Read tickets_clean.csv only. why: crew-plan step 1, cleaning is code's job`

* If you cannot say why, delete the rule.
* "why: good practice" does not count. The reason has to point at your own plan.

### 16. A notebook, not a brain

![A notebook, not a brain](../../admin/tools/art/M08/memory_layers.png)

### 17. Test the memory

* Start a **brand-new** Claude Code session on your repository.
* Ask: "What are this crew's rules, and why?"
* Save its first answer, unedited, to `ai/memory-test.md`. Commit.
* Then write `memory-test.md` yourself: **Came from**, **Got right**, **Did not know**.
**Why:** module 9 and Project 3 run the crew in sessions you did not start.

### 18. Act 3 · Run it and reconcile

The crew runs. Then you compare its numbers with your own count.

1. **Act 1 · Clean it with code, count it yourself**: CP1 to CP4 · 6 pts
2. **Act 2 · Write the crew down**: CP5 to CP7 · 4 pts
3. **Act 3 · Run it and reconcile**: CP8 to CP11 · 9 pts **(this act)**
4. **Act 4 · Hand it to Whitlock**: CP12 to CP14 · 5 pts

### 19. The receipt

* `handoff.json`: `count_in`, the ticket IDs, the `sha256` of `tickets_clean.csv`.
* The hash comes from `sha256sum`, run as a command. Never typed by the model.
* `findings.json` copies the receipt back and adds `count_out`.
* `readback.py`, run by the hook, fails if anything disagrees.

### 20. Three numbers, one answer

| If this disagrees | It usually means |
|---|---|
| your count vs. tickets_clean.csv | clean.py lost or kept the wrong row |
| tickets_clean.csv vs. count_in | the Gatherer read something else |
| count_in vs. count_out | the Investigator dropped or merged tickets |
| the hash | the file changed after the receipt was written |

### 21. drop-log.md: when a ticket goes missing

Most likely the "awkward" ticket, but any ticket can go missing. For each one, write down:

* Which ticket, by ID. Which step lost it. Why: quote the raw line.
* How you noticed: which number disagreed with which.
* The fix commit, and the re-run with the numbers agreeing.
* **Commit every run, even the wrong ones.** The drop is the evidence.

### 22. Act 4 · Hand it to Whitlock

Whitlock reads a page and a link, not JSON.

1. **Act 1 · Clean it with code, count it yourself**: CP1 to CP4 · 6 pts
2. **Act 2 · Write the crew down**: CP5 to CP7 · 4 pts
3. **Act 3 · Run it and reconcile**: CP8 to CP11 · 9 pts
4. **Act 4 · Hand it to Whitlock**: CP12 to CP14 · 5 pts **(this act)**

### 23. What Whitlock reads

* `findings.md`: one cause or more? Check it yourself against the cleaned CSV.
* `build-notes.md`: where the build matched your crew plan, where it did not, one rule you would change.
* **Draw the crew you built** in `build-notes.md` as a Mermaid diagram (next slide).
* Pull request: your count, `count_in`, `count_out`, and the ticket ID from `drop-log.md`.

### 24. What a Mermaid diagram is

![What a Mermaid diagram is](../../admin/tools/art/M08/mermaid_example.png)

### 25. Whitlock's dashboard: an artifact

* An **artifact** is a page Claude makes for you in a claude.ai chat. You can open it on its own and share it by link.
* Paste your final `findings.json` into a chat. Ask for a one-page dashboard: tickets in, tickets out, tickets by share and cause, the "awkward" ticket.
* Publish it, put the link and the numbers in `dashboard.md`.
* Check its numbers against `findings.json` first. It is only as true as the file it came from.

### 26. Example dashboard artifact

![Example dashboard artifact](../../admin/tools/art/M08/dashboard_mock.png)

### 27. Module 8, on one page

|  | What you produce | Due |
|---|---|---|
| Module 8 lab | A crew, a receipt, a reconciled count: one PR | Thu 12 Nov, 9:00 pm |
| Journal 8 | journal/module-08.md | Thu 12 Nov, 9:00 pm |

### 28. What each act produced

Module 9 tries to break this crew. Your mission: keep it working.

1. **Act 1 · Clean it with code, count it yourself**: export, clean.py, count.md
2. **Act 2 · Write the crew down**: CLAUDE.md, memory test, Skill, subagent, hook
3. **Act 3 · Run it and reconcile**: handoff.json, findings.json, drop-log.md
4. **Act 4 · Hand it to Whitlock**: findings.md, build-notes.md with a picture, a dashboard, a PR
