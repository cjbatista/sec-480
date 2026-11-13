# SEC 480: Advanced AI Practicum

## Module 9 slides

Slide content from the session. Speaker commentary is not included.

### 1. Module 9 · Synthesis

Nothing leaked, nothing lost.

### 2. Where we've been → where it lands this week

| Where we've been | Where it lands this week |
|---|---|
| Module 8: your crew | It ran on a new export and spread a password. This week you fix it |
| Module 8: count.md, by hand | Your count catches a missing ticket. This week it becomes a check that runs by itself |
| Module 8: readback.py | It checks the handoff only. A ticket lost before the handoff slips past it |
| What you do | Have your module 8 crew, count.md and readback.py open. You use all three this week |

### 3. Monday morning

![Monday morning](../../admin/tools/art/M09/sixth_finding.png)

### 4. What happened

* A user typed their password into a ticket.
* The crew did what it was built to do: read every ticket and quote the evidence. That is how the password spread.
* The AI model read it. The Investigator copied it into `findings.md`, a file anyone with access to the repository can open.
* As soon as she saw it, Whitlock had the password reset, so that one is dead. The new one appears nowhere.
**What you do:** say, in one sentence, what went wrong. Nothing in the crew broke.

### 5. Where the password went

![Where the password went](../../admin/tools/art/M09/leak_path.png)

### 6. Whitlock's two sentences

"Make sure the crew never sees a password again. And don't fix it by throwing tickets away: that user still can't save their files."

* The first sentence is what the crew must **not see**.
* The second is what it must **not lose**.
**What you do:** keep both sentences in mind. Every act answers one of them.

### 7. What this module is for

* **Keep passwords away from the AI.** Ticket text is fine: reading tickets is the crew's job. A password is not.
* Passwords are this week's example. The same rule covers any sensitive data: ID numbers, card numbers, private keys.
* The new skill is **data handling**: deciding what an AI must never see, and making code enforce it.
* The fix has one condition: **it must not lose a ticket.**
**What you do:** hold on to the rule: code decides what the AI sees.

### 8. Why the second sentence matters

![Why the second sentence matters](../../admin/tools/art/M09/counts.png)

### 9. What a temporary password looks like

* On a reset, the desk issues a **temporary password**: a capital word, a dash, four digits, a dash, two letters.
* `Harbor-4417-qx` · `Maple-2291-kz` · `Ridge-0058-tb`
* One description that matches all of them is a **pattern**: `[A-Z][a-z]+-[0-9]{4}-[a-z]{2}`
* Your export has its own password. The pattern is the same for everyone.
**What you do:** match the pattern to the password in the ticket.

### 10. The module in one picture

Two checks you will build: `no_password_test.sh` (act 2) and `nothing_dropped_test.sh` (act 3).

**What you do:** follow the arrows. This is the order you work in.

1. **Find it by hand**: where-the-password-is.md
2. **Scrub it with code**: before any AI reads it
3. **Check, twice**: no password; nothing dropped
4. **Tell Whitlock**: incident-note.md

### 11. Using AI on this assignment

| Allowed | Not allowed |
|---|---|
| Claude writes your code: the script that scrubs the password, and the two checks | Pasting the raw export, or the password, into any chat. That is this week's leak |
| Claude drafts your CLAUDE.md rule | Claude finding the password for you. In act 1 you find it by hand |
| The crew is AI, by design | Claude writing your note to Whitlock. In act 4 you write it |
| Grade effect | Using AI as allowed costs nothing. A file you must write yourself, written by Claude, scores as missing |

### 12. What the checker reads

| The checker looks at | So what you do is |
|---|---|
| Who committed your two hand-written files | Write where-the-password-is.md and incident-note.md in GitHub's web editor |
| A second export you have never seen | Make your scrub and your nothing-dropped check work on any export, not only yours |
| Its own broken copy, with a different ticket removed | Write no ticket IDs or counts into your check |
| The order of your commits | Commit each check output on its own, the fail before its pass |
| What you do | Work one step at a time. That is all four |

### 13. Act 1 · Scrub the password before the crew sees it

The problem: the password is in the export the crew reads.

**What you do:** find it, rule it out, scrub it.

1. **Act 1 · Scrub the password before the crew sees it**: 3 pts **(this act)**
2. **Act 2 · Build the password check**: 2 pts
3. **Act 3 · Rerun the crew and prove the fix**: 5 pts
4. **Act 4 · Tell Whitlock it is fixed**: 2 pts

### 14. Find it by hand first

* Open your raw export in **GitHub's file viewer**, not in Claude.
* In **GitHub's web editor**, write `where-the-password-is.md`: one line, the ticket ID and the column. Example: `SD-2214 · Summary`
* Where it is, not what it is: never copy the password itself.
* Commit it **before** `scrub_passwords.py` exists, then `git pull` in Claude Code.
**What you do:** find it yourself and write down where.

### 15. CLAUDE.md, a refresher

* `CLAUDE.md` is a file of standing rules at the top of your repository. You wrote one in module 8.
* Every Claude Code session reads it first, before your first message.
* Each rule ends with a **why**, so anyone reading it knows what the rule protects.
* It is an instruction, not a lock. Claude follows it; code enforces it. That is why you also scrub and check.
**What you do:** open your CLAUDE.md from module 8 before you add to it.

### 16. Tell the crew the rule

Add one rule to `CLAUDE.md`, with its why:

`- Never open data/tickets_export.csv. why: it can hold passwords; scrub_passwords.py removes them before any AI reads the file.`

* Add it **now**, before you ask Claude for any code, so Claude never opens the raw file.
**What you do:** add the rule and commit it.

### 17. If Claude saw it anyway

* Without the rule, Claude may open the raw export to learn its columns. Then the password is in that session.
* You cannot take back what a model has read. The real fix is a reset, which Whitlock already did.
* Add the rule, then start a **new** Claude Code session.
* Say what happened in your note, under **What leaked**. Saying so costs nothing.
**What you do:** if it happened, write it down and start fresh.

### 18. Scrub it with code

* **Scrub** means: replace the password with `[REMOVED]` and keep the ticket.
* Ask Claude for `scrub_passwords.py`. Describe the pattern **in words, not symbols**: "a capital word, a dash, four digits, a dash, two letters". Never show it the file or the password.
* It writes `tickets_scrubbed.csv`: 8 tickets in, 8 out. It must work on **any** export: the checker runs it on one you have never seen.
**What you do:** describe the pattern, get the code, run it.

### 19. Where the AI starts reading

![Where the AI starts reading](../../admin/tools/art/M09/the_line.png)

### 20. Act 2 · Build the password check

The problem: "I scrubbed it" is a claim.

**What you do:** build a check that fails when a password is there.

1. **Act 1 · Scrub the password before the crew sees it**: 3 pts
2. **Act 2 · Build the password check**: 2 pts **(this act)**
3. **Act 3 · Rerun the crew and prove the fix**: 5 pts
4. **Act 4 · Tell Whitlock it is fixed**: 2 pts

### 21. A check that searches for the pattern

* `no_password_test.sh` searches files for the pattern.
* Found one: it prints the file and line number, **never the password**, and fails (its exit code is not 0; check with `echo $?`).
* Found none: it passes.
* Raw export first: it **must fail**. Then the scrubbed copy: it must pass. **Two commits: the fail, then the pass.**
**What you do:** watch it fail before you trust it.

### 22. Watch it fail, then watch it pass

![Watch it fail, then watch it pass](../../admin/tools/art/M09/watch_fail.png)

### 23. Act 3 · Rerun the crew and prove the fix

The problem: a password gets through, or a ticket goes missing.

**What you do:** rerun it, then prove both.

1. **Act 1 · Scrub the password before the crew sees it**: 3 pts
2. **Act 2 · Build the password check**: 2 pts
3. **Act 3 · Rerun the crew and prove the fix**: 5 pts **(this act)**
4. **Act 4 · Tell Whitlock it is fixed**: 2 pts

### 24. Rerun the crew

* Run the crew from module 8, now on the scrubbed copy.
* Run `no_password_test.sh` on all the crew wrote: `handoff.json`, `findings.json`, `findings.md`. It must pass: **1 output.**
* If it fails, the password got through. Fix it and run again.
* **Commit every crew run, even the wrong ones.** A fixed failure is evidence, not a mistake.
**What you do:** rerun the crew and check what it wrote.

### 25. Your hand count, made automatic

* `nothing_dropped_test.sh` lists every ticket ID in the **raw export**, using code: all 8.
* It checks each is in `findings.json` exactly once. Missing one: it fails and names it. No ticket IDs or counts written in.
* Starting from the raw export, it sees a ticket lost before the handoff. `readback.py` cannot.
**What you do:** build the check, then compare the test's list with your own count.

### 26. Watch it fail on a broken copy

* A **broken copy** is a copy of your findings with one ticket deleted on purpose.
* Run the check on it. The check still knows all 8 from the raw export, so it fails and names the missing one.
* Run it on the real `findings.json`: it must pass. The checker also makes its own broken copy.
* **Two commits: the fail, then the pass.**
**What you do:** break a copy on purpose; watch it fail.

### 27. Two runs, two answers

![Two runs, two answers](../../admin/tools/art/M09/broken_copy.png)

### 28. Two checks, five outputs

| Check | Its one question | Run on → result |
|---|---|---|
| no_password_test.sh | Is any password left? | raw export → fail · scrubbed copy → pass · crew output → pass |
| nothing_dropped_test.sh | Is every ticket still there? | broken copy → fail · real findings → pass |
| What you do | Commit all five, one at a time | Each fail goes in before its pass |

### 29. Act 4 · Tell Whitlock it is fixed

The problem: she needs to know, not believe.

**What you do:** write her one page, then open the **pull request**.

1. **Act 1 · Scrub the password before the crew sees it**: 3 pts
2. **Act 2 · Build the password check**: 2 pts
3. **Act 3 · Rerun the crew and prove the fix**: 5 pts
4. **Act 4 · Tell Whitlock it is fixed**: 2 pts **(this act)**

### 30. incident-note.md

* **What leaked:** one temporary password, in which ticket.
* **Where it went:** the AI model, `findings.md`.
* **What I changed:** `scrub_passwords.py` and the `CLAUDE.md` rule.
* **How I know:** the five check outputs, pasted as they ran.
* Then a **pull request**: the ticket ID and the five check results.
**What you do:** write it yourself, in GitHub's web editor.

### 31. What a good note looks like

![What a good note looks like](../../admin/tools/art/M09/incident_note.png)

### 32. The ladder

![The ladder](../../admin/tools/art/M09/ladder.png)

### 33. Module 9, on one page

|  | What you produce | Due |
|---|---|---|
| Module 9 lab | A scrubbed export, two checks seen failing and passing, a note: one pull request | Thu 19 Nov, 9:00 pm |
| Journal 9 | journal/module-09.md | Thu 19 Nov, 9:00 pm |
| Survey S03 | surveys/S03.md | Thu 19 Nov, 9:00 pm |
| Project 3 | The crew runs on its own: its own brief | Thu 19 Nov, 9:00 pm |
| What you do | Start with act 1 today: find the password by hand |  |

### 34. What each act produced

Nothing leaked. Nothing lost. Both proved.

**What you do:** check your repository has all four.

1. **Act 1 · Scrub the password before the crew sees it**: the rule and the scrubbed copy
2. **Act 2 · Build the password check**: a check, seen failing
3. **Act 3 · Rerun the crew and prove the fix**: a clean run, five outputs
4. **Act 4 · Tell Whitlock it is fixed**: the note and a pull request
