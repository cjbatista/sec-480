<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# One handoff

**Assigned:** Friday 6 November. **Due:** Thursday 12 November, 9:00 pm. One week, the same as
every module.

## The situation

Last week Whitlock asked whether AI could take the first pass on the access-denied tickets. You
scouted it and wrote `crew-plan.md`: which steps an agent should do, which a person should, what
each step hands the next, and where the state lives in between.

This week she takes you up on it.

She has exported every ticket in the service desk's Google Sheet to a CSV file and put your copy
in your evidence pack. Her request is one sentence:

> "Take every open access-denied ticket in that export and tell me what is behind them. If two
> tickets have the same cause, say so. If they do not, say that too."

You will build a crew of two agents to do it. A **Gatherer** turns the export into a clean,
counted list. An **Investigator** reads that list and works out causes. Between them sits **one
handoff file**, and nothing else passes from one to the other.

### The ticket nobody notices is missing

Here is the part of the story that is about you.

One of your open tickets is "awkward". It is a real, open, access-denied ticket, and something
about the way it sits in the export makes it easy to lose. It is up to you to find out which one.
A crew that loses it gives no error and no warning. It hands Whitlock a tidy report about seven
tickets and says it is finished, when there are eight.

That is the failure this unit is about: **the handoff between agents did nothing, and everything
looked fine.**

**Losing it costs you no points.** Most crews will lose it on the first run. The points are for
noticing it, proving it, and fixing it. A crew that never lost it still has to show you know which
ticket it was and what would have lost it.

## Where this comes from

> **Callbacks.**
>
> * **Module 7, your crew plan.** `module_07/crew-plan.md` is the blueprint. Every line you
>   write into `CLAUDE.md` this week points back at a step in it.
> * **Module 5, the queue.** The Owner column said agent or person for each step. A handoff is
>   where ownership changes hands, and that is where work goes missing.
> * **Project 2, the unattended log.** Your scheduled run said it worked. This week the crew
>   will say it worked too. The receipt is how you check instead of believing it.

## What this module is really about

| | A crew that says it worked | A crew that proves it worked |
|---|---|---|
| What the Gatherer reports | "Done." | A **receipt**: 8 tickets in, their IDs, and the file's fingerprint (its sha256 hash) |
| What the Investigator reports | "Here is a report." | The receipt repeated back word for word, then 8 findings out |
| How you know nothing was lost | You read the report and it looks right | `readback.py` compares tickets in with tickets out, and you counted them yourself first |
| Who filters the data | The AI model, possibly differently each time | `clean.py`, the same way every time, before any agent sees it |

The last row matters as much as the others. **Cleaning a CSV is a job for code, not a model.**
Code does it the same way every time, and you can read what it did. A model does it plausibly,
and plausibly is how tickets disappear.

## The crew you are building

```mermaid
flowchart LR
    S[(Google Sheet)] -->|File > Download > CSV| R[tickets_export.csv<br/>untouched]
    R -->|clean.py| C[tickets_clean.csv]
    C --> G[Gatherer<br/>a Skill]
    G -->|writes| H{{handoff.json<br/>count_in, IDs, sha256}}
    H --> I[Investigator<br/>a subagent]
    I -->|writes| F[findings.json + findings.md<br/>receipt echoed, count_out]
    H -.-> RB[readback.py<br/>run by a hook]
    F -.-> RB
    RB -->|N in = N out?| OK[pass or stop]
```

Four Claude Code pieces, each with one job:

| Piece | Where it lives | Its one job | How it starts |
|---|---|---|---|
| `CLAUDE.md` | the root (top) of your repository | The crew's standing rules, each with its reason | Nothing to start: read at the start of every session |
| A Skill | `.claude/skills/<name>/SKILL.md` | How the Gatherer turns the cleaned CSV into `handoff.json` | You ask in plain words; Claude Code loads it |
| A subagent | `.claude/agents/<name>.md` | The Investigator: reads only `handoff.json` and the cleaned CSV | You ask in plain words; Claude Code hands it the work |
| A hook | `.claude/settings.json` | Runs `readback.py` after the crew finishes, so the count check is not optional | Nothing to start: it fires on its own |

* **`CLAUDE.md`** is a file of standing rules at the top of your repository. Every Claude Code
  session reads it before anything else, so the rules carry from one session to the next.
* **A Skill** is a written procedure in a file. Claude loads it by itself when your request
  matches what the Skill says it is for, and follows its steps.
* **A subagent** is a second Claude with its own instructions and its own memory. It knows only
  what you hand it, which is exactly what keeps the handoff honest.
* **A hook** is a command Claude Code runs for you at a set moment. It runs every time, whether
  the model remembers to or not.

There is no launch command for the Skill or the subagent. You ask once, in plain words, and
Claude Code uses them: *"Gather the open tickets, then hand them to the investigator."*

## How this lab works

**Four acts. An act is one of the numbered sections below**, and each one states what it is
worth and how you know it worked. They run in order: you count before the crew runs, and you
write the rules before the crew reads them.

**Fourteen checks are marked through the acts, CP1 to CP14,** 24 points in all.

| Act | What it produces | Points |
|---|---|---|
| 1 · Clean it with code, count it yourself | raw export, `clean.py`, cleaned CSV, `count.md` | 6 |
| 2 · Write the crew down | `CLAUDE.md`, a memory test, a Skill, a subagent, a hook, `readback.py` | 4 |
| 3 · Run it and reconcile | `handoff.json`, `findings.json`, `drop-log.md` | 9 |
| 4 · Hand it to Whitlock | `findings.md`, `build-notes.md` with a Mermaid picture, a dashboard artifact, a pull request | 5 |

Everything goes in `module_08/` on a branch called `module_08`, except the `.claude/` directory
and a root `CLAUDE.md`, which Claude Code looks for at the top of the repository.

**You work in Claude Code on the web.** Nothing to install. Python and bash are already there.

## Using AI on this assignment

**Allowed:** AI writes code and runs the crew here: `clean.py`, `readback.py`, the Skill, the
subagent, the hook, drafts of `CLAUDE.md`, and the dashboard artifact in act 4. The crew itself is
AI, by design.
**How:** read what it wrote and comment every rule in `clean.py`; commit each act on its own, in
order; under an `## AI use` heading in `build-notes.md`, say which Claude product you used
(claude.ai chat, Claude Code) and the prompts that mattered.
**Not allowed:** an agent counting tickets for `count.md` (act 1's count is yours, by hand);
editing the raw export; an AI answer pasted in place of your own work in `count.md`,
`drop-log.md`, `memory-test.md` or `build-notes.md`. (AI answers belong in `ai/`, saved as they
came back, where an act asks for them.)
**Grade effect:** each check scores what your own repository proves: your export, your count, your
hash, your commit order. Disclosed AI use costs nothing. A `count.md` committed after the crew ran
loses CP4's order point. A paste that misses what an act asks scores as missing work for that check.

**Why it works this way:** AI is a tool here, not a stand-in. Pasting this page into a chat cannot
produce your export, your count or your hash, so the proof stays yours.

---

## Act 1: clean it with code, count it yourself (6 points)

No agents yet. You are getting the data into a state an agent can be trusted with, and writing
down the number the crew will be held to.

### Set up first

```bash
git switch -c module_08
mkdir -p module_08/data
cp <your evidence pack>/tickets_export.csv module_08/data/
git add module_08/data/tickets_export.csv
git commit -m "M08: Whitlock's export, untouched"
```

Four issues in GitHub, one per act, each with an owner, a date you believe, and attached to
`Milestone_03`. They go in before the first commit of real work.

### Do not edit the export

Commit it exactly as it arrived. Not opened and re-saved in a spreadsheet, not tidied by hand.
The checker compares it byte for byte against the copy made for you. Any cleaning happens to a
copy, in code.

### Write `clean.py`

`module_08/clean.py` reads `data/tickets_export.csv` and writes `data/tickets_clean.csv`: one
header row, then one row per **open access-denied ticket**, nothing else. Read the pack's
`README.md` for what "open" means. It is not the same as "the Status column says Open".

AI may write it. Then **read it**, and put a comment above each rule saying
what it is for. Things worth a rule:

* the CSV may not be as tidy as the first ten lines suggest
* a field can contain commas, quotes, or a line break
* a value can be spelled or capitalised more than one way
* a header row can appear more than once

Run it twice. The output must be identical both times:

```bash
python3 module_08/clean.py && sha256sum module_08/data/tickets_clean.csv
python3 module_08/clean.py && sha256sum module_08/data/tickets_clean.csv
```

### Count it yourself

Now, without any agent, count the open access-denied tickets in the raw export. **Why by hand:**
this number is what the whole crew gets held to. If an agent counted it, you would be checking the
crew against itself. Open it in the
GitHub file viewer, or `cat` it, and go row by row. Write `module_08/count.md`:

```
My count: 8
How I counted: read every row of the raw export, including below the first blank line
SD-....
SD-....
```

One ID per line. Then compare your list with `tickets_clean.csv`. If they disagree, one of them
is wrong, and you now know where to look. Fix `clean.py` if it is the code.

Commit `count.md` **before** anything in Act 3 exists. The order in your history is what makes
your count a prediction rather than a copy.

> **CP1 (1 point).** Four issues, owner and date on each, on `Milestone_03`, created before the
> first commit of real work.
>
> **CP2 (1 point).** `data/tickets_export.csv` is your pack's file, unedited, committed.
>
> **CP3 (2 points).** `clean.py` and `data/tickets_clean.csv` are committed. Every rule in
> `clean.py` has a comment saying what it is for, and running it twice gives the same hash.
>
> **CP4 (2 points).** `count.md` holds your count, how you counted, and the ticket IDs (1 point),
> and it is committed before `handoff.json` first appears (1 point). Missing the awkward ticket
> here costs nothing in this check: Act 3 is where you find it.

**You know it worked when** your own count and `tickets_clean.csv` list the same IDs, and you can
say which row in the raw export was the hardest one to read.

**Commit:** `M08 act 1: export, clean.py, my count`

**Produces:** `module_08/data/tickets_export.csv`, `clean.py`, `data/tickets_clean.csv`,
`count.md`, four issues.

---

## Act 2: write the crew down (4 points)

Still no running. You are writing the rules the crew follows, and every rule has to earn its
place.

### `CLAUDE.md`: every line carries a why

Open `module_07/crew-plan.md`. Each step in it says who does it, what it hands on, and where the
state lives. Your `CLAUDE.md` turns that into standing rules. **Every rule line ends with a
reason, and the reason points at your crew plan.** The shape:

```markdown
- Never read tickets_export.csv; read tickets_clean.csv only. why: crew-plan step 1 says cleaning is code's job, so the agent must not redo it differently
- The Investigator reads handoff.json and nothing else from the Gatherer. why: crew-plan step 3, state lives in one file so I can check it
```

If you cannot write the why, the rule may not belong. Delete it rather than invent a reason. A
short file where every line is defended beats a long one copied from somewhere.

`N` is the number in the Step column of your module 7 table. The file goes at the root (top) of
your repository, named `CLAUDE.md`, so every session finds it.

### Test the memory: a notebook, not a brain

Claude does not remember your last session. What carries from one session to the next is what is
written down. That is why the crew's rules live in a file and not in a conversation.

| Where it is kept | Who reads it | Survives a new session? |
|---|---|---|
| The conversation you are in | This session only | No |
| `CLAUDE.md` in your repository | Every Claude Code session on this repository, at the start | Yes |
| claude.ai Project instructions and memory | claude.ai chats in that Project | Yes, but Claude Code does not see them |

Prove it. Start a **brand-new** Claude Code session on your repository, with nothing typed before,
and ask: *"What are this crew's rules, and why?"* Save its first answer, unedited, to
`module_08/ai/memory-test.md` and commit it. Then write `module_08/memory-test.md` yourself, three
lines:

```
Came from: <the file the answer came from>
Got right: <one rule it stated correctly, with its why>
Did not know: <one thing you said in an earlier session but never wrote down>
```

**Why:** a crew that only works while you are in the room is not a crew. Module 9 and Project 3
run it in sessions you did not start.

### The Skill: the Gatherer

`.claude/skills/gather-tickets/SKILL.md` (name it what you like). It tells Claude how to turn
`tickets_clean.csv` into `module_08/handoff.json`, and nothing more. The receipt it must write:

```json
{
  "made_by": "gatherer",
  "source": "module_08/data/tickets_clean.csv",
  "sha256": "<sha256 of tickets_clean.csv>",
  "count_in": 8,
  "ticket_ids": ["SD-....", "..."]
}
```

The hash comes from `sha256sum`, run as a command, not typed by the model. Say so in the Skill.

### The subagent: the Investigator

`.claude/agents/investigator.md`. Its instructions say it reads `handoff.json` and the cleaned
CSV, nothing else, and writes two files:

* `module_08/findings.json`: the receipt copied back exactly under `"receipt"`, a `"count_out"`,
  and a `"tickets"` list with one entry per ticket: `{"id": "SD-....", "share": "...", "finding": "..."}`
* `module_08/findings.md`: the same findings in plain sentences for Whitlock

### The hook and `readback.py`

`module_08/readback.py` is short. It loads both JSON files and exits non-zero, with a message,
if any of these is false:

| Check | Why it is there |
|---|---|
| the receipt's `sha256` matches `tickets_clean.csv` right now | the Gatherer read the file you think it read |
| `findings.json` echoes the same receipt | the Investigator got the handoff, not something else |
| `count_out == count_in` | nothing went missing between the two |
| the set of IDs out equals the set of IDs in | not just the same number, the same tickets |

Then wire it into `.claude/settings.json` as a hook, so Claude Code runs it when the crew stops.
A `Stop` hook works; so does a `PostToolUse` hook on writes to `findings.json`. Test it by
hand first:

```bash
python3 module_08/readback.py; echo "exit $?"
```

> **CP5 (2 points).** `CLAUDE.md` exists, every rule line ends with a `why:` and most of them
> name a step in your `crew-plan.md`, with no rule that only makes sense for someone else's crew
> (1 point). The memory test: `ai/memory-test.md` committed after `CLAUDE.md`, and your three
> lines in `memory-test.md` (1 point).
>
> **CP6 (1 point).** A Skill and a subagent exist under `.claude/`, each limited to its one job.
>
> **CP7 (1 point).** `readback.py` exists, a hook in `.claude/settings.json` runs it, and it
> fails when you break it on purpose (delete one ID from a copy of `findings.json` and try).

**You know it worked when** you can point at any line in `CLAUDE.md` and say which step of your
crew plan it serves, and `readback.py` fails on a broken copy and passes on nothing yet.

**Commit:** `M08 act 2: crew written down`

**Produces:** `CLAUDE.md`, `.claude/skills/...`, `.claude/agents/...`, `.claude/settings.json`,
`module_08/readback.py`, `module_08/memory-test.md`, `module_08/ai/memory-test.md`.

---

## Act 3: run it and reconcile (9 points)

The biggest act. The crew runs, and you hold it to the number you wrote down in Act 1.

### Run it

In Claude Code on the web, ask for the job in plain words, for example: *"Gather the open
tickets, hand them to the investigator, and write the findings."* Let the crew do it. Watch what
it reads.

**Commit what comes out, every time, even when it is wrong.** A run that dropped a ticket is
evidence. Do not tidy it out of the history.

```bash
git add module_08/handoff.json module_08/findings.json module_08/findings.md
git commit -m "M08 run 1: as produced"
```

### Reconcile

Three numbers have to agree: **your count** from `count.md`, **`count_in`** in the receipt, and
**`count_out`** in the findings. Check the IDs too, not only the totals.

| If this disagrees | It usually means |
|---|---|
| your count vs. `tickets_clean.csv` | `clean.py` lost or kept the wrong row |
| `tickets_clean.csv` vs. `count_in` | the Gatherer read something other than the cleaned file |
| `count_in` vs. `count_out` | the Investigator dropped or merged tickets |
| the hash does not match | someone changed the file after the receipt was written |

### When a ticket goes missing: `drop-log.md`

Write `module_08/drop-log.md`. It is the most valuable file in the module.

If a ticket went missing at any point. It is most likely the "awkward" one, but any ticket can
go missing, so check them all. For each one:

1. **Which ticket.** Its ID.
2. **Where it went missing.** Which layer: `clean.py`, the Gatherer, or the Investigator.
3. **Why.** What about that row made it easy to lose. Quote the raw line or lines.
4. **How you noticed.** Which number disagreed with which.
5. **The fix,** and the commit that holds it. Then the re-run, committed, with the numbers agreeing.

If nothing ever went missing, the file still exists. It names the ticket in your export that was
most likely to be lost, shows what would have lost it (run a one-line `grep` or a naive filter
against the raw export and paste the result), and says what in your build prevented it.

> **CP8 (2 points).** Your final `handoff.json` holds a receipt whose `sha256` matches your committed
> `tickets_clean.csv`, and whose `count_in` and IDs match the rows in it. Earlier runs that
> disagreed do not count against you: the final one has to reconcile.
>
> **CP9 (2 points).** `findings.json` echoes the receipt exactly, and `count_out` equals
> `count_in`, with the same IDs.
>
> **CP10 (2 points).** The awkward ticket is in the final findings, and `readback.py` passes on
> the final run. This is the fix.
>
> **CP11 (3 points).** This is the noticing. A run that dropped the ticket, committed and then
> fixed, earns full marks here. `drop-log.md` names the ticket by ID, the layer, the reason with the raw
> line quoted, how you noticed, and the fix commit. If nothing dropped, it shows what would have
> dropped it and why your build did not.

**You know it worked when** your count, `count_in` and `count_out` are the same number, the IDs
are the same set, and `readback.py` says so without you checking by eye.

**Commit:** `M08 act 3: reconciled, N in = N out`

**Produces:** `module_08/handoff.json`, `findings.json`, `findings.md`, `drop-log.md`, and the
history of every run.

---

## Act 4: hand it to Whitlock (5 points)

Whitlock does not read JSON. She reads `findings.md`, and she asked two questions: what is
behind these tickets, and do any share a cause.

### Check the findings yourself

Read `findings.md` against the cleaned CSV. Do the tickets group the way the crew says? Is any
ticket on a different share from the rest? A crew that lost the awkward ticket on its first run
often reports one cause; check whether the true answer is one cause or more. Correct
`findings.md` if it is wrong, and say in it what you changed.

### `build-notes.md`: the plan against what you built

Short. Three parts:

1. **Where the build matched your crew plan.** One or two lines.
2. **Where it did not, and why.** Every crew plan is wrong somewhere once it meets real data.
   Which step moved, split, or turned out to belong to code rather than an agent?
3. **One `CLAUDE.md` rule you would cut or change** after watching the crew run, and why.
4. **Your crew as built, as a picture.** A Mermaid diagram in a ` ```mermaid ` block: every piece
   that ran, and every file handed from one to the next. GitHub draws it when you view the file.
   Start from this and change it to match what you built:

   ```mermaid
   flowchart LR
       E[tickets_export.csv] -->|clean.py| C[tickets_clean.csv]
       C --> G[Gatherer, a Skill]
       G -->|handoff.json| I[Investigator, a subagent]
       I --> F[findings.json + findings.md]
   ```

   A Mermaid diagram is a few lines of text that GitHub turns into a picture. The left side is
   what you type; the right side is what GitHub shows:

   ![Mermaid text on the left, the picture GitHub draws on the right](M08_mermaid_example.png)
5. **AI use.** Under an `## AI use` heading: which Claude product you used and the prompts that mattered.

### Whitlock's dashboard: an artifact

An **artifact** is a page Claude makes for you in a claude.ai chat: you can open it on its own
and share it by link. You shape how it looks by asking ("make the numbers bigger", "add a bar
chart"), and Claude redraws it.

Whitlock will not open a JSON file, but she will open a link. In a claude.ai chat, paste your final
`findings.json` and ask for a one-page dashboard artifact that shows: tickets in, tickets out, the
tickets grouped by share and cause, and which ticket was the awkward one. Publish it so it has a
link. Then write `module_08/dashboard.md`:

```
Dashboard: <the artifact link>
Tickets in: N    Tickets out: N    Awkward ticket: SD-....
```

Check the dashboard's numbers against `findings.json` before you send the link. An artifact is
only as true as the file it was made from. **Why:** module 9 and Project 3 add to this same
dashboard, so it becomes the page Whitlock checks every week.

### Open the pull request

From `module_08` into your default branch. In the description, three lines: your count, the
final `count_in` and `count_out`, and the ID of the ticket in `drop-log.md`.

> **CP12 (2 points).** `findings.md` answers Whitlock's question correctly for your export,
> including whether the tickets share one cause or more, and lists no closed or off-topic ticket.
>
> **CP13 (2 points).** `build-notes.md` names at least one real difference between your crew
> plan and your build, with the reason, and one rule you would change (1 point), and draws the
> crew as built in a Mermaid diagram (1 point).
>
> **CP14 (1 point).** A pull request from `module_08` exists with the three numbers and the
> ticket ID in its description, and `dashboard.md` links an artifact whose numbers match
> `findings.json`.

**You know it worked when** Whitlock could read `findings.md` alone and know what to fix first,
and you could show her the receipt if she asked "how do you know it got all of them?"

**Commit:** `M08 act 4: findings for Whitlock, build notes`

**Produces:** `module_08/findings.md` (final), `build-notes.md`, `dashboard.md`, a pull request.

---

## When it does not work

* **Claude Code will not load the Skill or the subagent.** Check the paths: `.claude/` at the top
  of the repository, `SKILL.md` in capitals, the subagent file ending `.md` with its frontmatter.
  If it still will not load, run the step by asking for it in plain words, say so in
  `build-notes.md`, and keep the files. The checks look at the files and the receipt.
* **The hook does not fire.** Run `readback.py` by hand after every run and paste its output into
  `drop-log.md`. Say in `build-notes.md` that the hook did not fire and what you tried.
* **Your count and the crew agree and both are wrong.** It happens. The pack's README defines
  open work. Read it again, then read the raw export below the first blank line.

## What you hand in

| File | Act |
|---|---|
| `module_08/data/tickets_export.csv`, `clean.py`, `data/tickets_clean.csv`, `count.md` | 1 |
| `CLAUDE.md`, `.claude/skills/.../SKILL.md`, `.claude/agents/....md`, `.claude/settings.json`, `module_08/readback.py`, `memory-test.md`, `ai/memory-test.md` | 2 |
| `module_08/handoff.json`, `findings.json`, `drop-log.md` | 3 |
| `module_08/findings.md`, `build-notes.md`, `dashboard.md`, the pull request | 4 |

Plus your journal entry at `journal/module-08.md`, due at the same time.

**Due Thursday 12 November, 9:00 pm.** Module 9 hardens this crew, so keep it working.
