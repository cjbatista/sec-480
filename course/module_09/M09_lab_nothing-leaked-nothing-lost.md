<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# Nothing leaked, nothing lost

**Assigned:** Friday 13 November. **Due:** Thursday 19 November, 9:00 pm. One week, the same as
every module. **Milestone:** `Milestone_03`. **Branch:** `module_09`.

## The situation

Monday morning. Over the weekend Whitlock ran your crew, the one you built in module 8, on this
week's ticket export. She reads the findings every week. The sixth finding said:

> SD-2214: access denied on the projects share. Requester says: "I even tried the temporary
> password you gave me, Harbor-4417-qx, still denied."

A user had typed their password into a ticket. The crew did what it was built to do: it read every
ticket and quoted the evidence. That is how the password spread. The AI model read it, and the
Investigator copied it into `findings.md`, a file anyone with access to the repository can open.
No error, no warning. Nothing in the crew broke.

As soon as she saw it, Whitlock had the password reset, so that one is dead. The new password
appears nowhere. Then she gave you two sentences:

> "Make sure the crew never sees a password again. And don't fix it by throwing tickets away:
> that user still can't save their files."

The first sentence is what the crew must **not see**. The second is what it must **not lose**.

### What this module is for

**Keep passwords away from the AI.** Ticket text is fine: reading tickets is the crew's whole job.
A password is not. Passwords are this week's example; the same rule covers any sensitive data, such
as ID numbers, card numbers and private keys.

The new skill is **data handling**: deciding what an AI must never see, and making code enforce it
instead of trusting the model to look away. The fix has one condition: **it must not lose a
ticket.**

### Why the second sentence is harder than it looks

The quick fix is code that deletes any row with a password in it. That loses the ticket, and your
module 8 hook will not notice. `readback.py` compares the Gatherer's handoff with the
Investigator's findings, and the ticket was gone before the handoff, so both sides say 7.

Your own hand count from module 8 would catch it: 8 open tickets in the export, 7 in the findings.
Checking by hand worked. This week it becomes a check that runs by itself.

## Where this comes from

| From | What you learned there | Where it lands this week |
|---|---|---|
| Module 8, your crew | Two agents, one handoff | It ran on a new export and spread a password. You fix it |
| Module 8, `count.md` | Count by hand before the crew runs | It becomes `nothing_dropped_test.sh` |
| Module 8, `readback.py` | Tickets in equal tickets out | It checks the handoff only. A ticket lost before it slips past |
| Module 5, break it on purpose | A test you have not seen fail is a guess | You watch both checks fail before you trust them |

## Words this lab uses

* **Temporary password.** What the desk issues on a reset. Always a capital word, a dash, four
  digits, a dash, two lower-case letters: `Harbor-4417-qx`, `Maple-2291-kz`, `Ridge-0058-tb`. Your
  export has its own, different from everyone else's.
* **Pattern.** One description that matches every temporary password. Written as a regular
  expression it is `[A-Z][a-z]+-[0-9]{4}-[a-z]{2}`. Read it left to right against `Harbor-4417-qx`:
  a capital, lower-case letters, a dash, four digits, a dash, two letters.
* **Scrub.** Always a verb with its object: scrub the password from the export. It means replace
  the password with `[REMOVED]` and **keep the ticket**.
* **Broken copy.** A copy of your findings with one ticket deleted on purpose, so you can watch a
  check fail.
* **Check output.** What a check printed, saved to a file under `module_09/runs/`, ending with the
  line `exit 0` (passed) or `exit 1` (failed).

## How this lab works

**Four acts.** Each one states its problem, what you do, what it is worth, and how you know it
worked. They run in order. **Twelve checks, CP1 to CP12, 12 points in all.**

| Act | What it produces | Points |
|---|---|---|
| 1 · Scrub the password before the crew sees it | `where-the-password-is.md`, a `CLAUDE.md` rule, `scrub_passwords.py`, the scrubbed copy | 3 |
| 2 · Build the password check | `no_password_test.sh`, two check outputs | 2 |
| 3 · Rerun the crew and prove the fix | a clean run, `nothing_dropped_test.sh`, a broken copy, three check outputs | 5 |
| 4 · Tell Whitlock it is fixed | `incident-note.md`, a pull request | 2 |

Everything goes in `module_09/` on a branch called `module_09`, except `CLAUDE.md` and `.claude/`,
which stay at the top of your repository where Claude Code looks for them.

**Two files are written in GitHub's web editor, not in Claude Code:** `where-the-password-is.md`
in act 1 and `incident-note.md` in act 4. In GitHub, switch to your `module_09` branch, open
`module_09/`, choose **Add file > Create new file**, write it, and commit directly to `module_09`.
Then, back in Claude Code, run `git pull` before you do anything else, so the two stay in step.

**Five check outputs, committed one at a time.** Each fail is committed before its pass, in its
own commit. The checker reads the order from your history.

You work in Claude Code on the web, as in module 8. Nothing to install.

## Using AI on this assignment

**Allowed:** Claude writes your code here: `scrub_passwords.py`, `no_password_test.sh`,
`nothing_dropped_test.sh`, changes to `clean.py`, and a draft of your `CLAUDE.md` rule. The crew
is AI, by design.
**How:** describe the password's pattern to Claude in words, never by showing it the export or the
password; commit each step on its own, in order; under an `## AI use` heading in
`incident-note.md`, list the prompts that mattered.
**Not allowed:** pasting the raw export, or the password, into any chat (that is this week's
leak); Claude finding the password for `where-the-password-is.md`; Claude writing
`incident-note.md`. Both of those files are yours, written in GitHub's web editor.
**Grade effect:** using AI as allowed costs nothing. If Claude saw the password anyway and you say
so in `incident-note.md`, that costs nothing either. A file the lab asks you to write yourself,
written by Claude instead, scores as missing work for its check.

**Why it works this way:** the password in your export is yours alone. Pasting this page into a
chat cannot produce your ticket ID, your commit order or your check outputs, so the proof stays
yours.

---

## Act 1: Scrub the password before the crew sees it (3 points)

**The problem:** the password is in the export, and the crew reads the export.
**What you do:** find it by hand, write the rule, then scrub it with code.

### Set up first

```bash
git switch main && git pull
git switch -c module_09
mkdir -p module_09/data module_09/runs
cp course/module_09/evidence/<your GitHub username>/tickets_export.csv module_09/data/
git add module_09/data/tickets_export.csv
git commit -m "M09: this week's export, untouched"
git push -u origin module_09
```

Four issues in GitHub, one per act, each with an owner and a date, attached to `Milestone_03`.

Your export arrived at `course/module_09/evidence/<your GitHub username>/`, with a README. Commit
the copy in `module_09/data/` exactly as it arrived. The password in it is already dead, and the raw export is
evidence. **It is the only file in your repository the password may ever appear in.**

### Find it by hand first

Open `module_09/data/tickets_export.csv` in **GitHub's file viewer**. Not in Claude, not in any
chat. Read it row by row until you find the temporary password.

Then, in GitHub's web editor, create `module_09/where-the-password-is.md`. One line: the ticket ID
and the column it sits in.

```
SD-2214 · Summary
```

Where it is, not what it is: **never copy the password itself**. Commit it before
`scrub_passwords.py` exists, then `git pull` in Claude Code.

**Why by hand:** your code gets checked against this line. If Claude found the password for you,
it would have had to read it, which is the leak.

### CLAUDE.md, a refresher

`CLAUDE.md` is the file of standing rules at the top of your repository that you wrote in
module 8. Every Claude Code session reads it first, before your first message. Each rule ends with
a `why:` so anyone reading it knows what the rule protects.

It is an instruction, not a lock. Claude follows it; code enforces it. That is why this act ends
with a script, and act 2 with a check.

### Tell the crew the rule

Add one rule to `CLAUDE.md`, with its why, **before you ask Claude for any code**:

```
- Never open module_09/data/tickets_export.csv. why: it can hold passwords;
  scrub_passwords.py removes them before any AI reads the file.
```

Commit it. The order matters: the session that writes `scrub_passwords.py` must not read the
export to do it.

### If Claude saw it anyway

Without the rule, Claude may open the raw export to learn its columns. Then the password is in that
session. You cannot take back what a model has read; the real fix is a reset, which Whitlock has
already done. Add the rule, start a **new** Claude Code session, and say what happened in your
note under **What leaked**. That is the whole remedy.

### Scrub it with code

Ask Claude for `module_09/scrub_passwords.py`. Describe the pattern **in words, not symbols**: "a
capital word, a dash, four digits, a dash, two letters." Never show it the file or the password.
Claude can write the code without seeing either.

What the script must do:

* `python3 module_09/scrub_passwords.py <input.csv> <output.csv>`. With no arguments it reads
  `module_09/data/tickets_export.csv` and writes `module_09/data/tickets_scrubbed.csv`.
* Replace every match of the pattern with `[REMOVED]`. **Keep every row**: 8 open tickets in, 8 out,
  and every other row too.
* Work on the file's text, so nothing else in the export changes. Your module 8 `clean.py` still
  has to read it, quirks and all.
* It must work on **any** export in this format, not only yours. The checker runs it on a second
  export with a password you have never seen.

```bash
python3 module_09/scrub_passwords.py
git add module_09/scrub_passwords.py module_09/data/tickets_scrubbed.csv
git commit -m "M09: scrub passwords with code"
```

> **CP1 (1 point).** `data/tickets_export.csv` matches your pack byte for byte, and
> `where-the-password-is.md` names the right ticket and column, does not contain the password, and
> was committed in GitHub's web editor.
>
> **CP2 (1 point).** Order: `where-the-password-is.md` and the `CLAUDE.md` rule naming
> `tickets_export.csv` were both committed before `scrub_passwords.py` first appeared.
>
> **CP3 (1 point).** `scrub_passwords.py` keeps every row and leaves nothing that matches the
> pattern, on your export and on the second export the checker gives it.

**You know it worked when** `tickets_scrubbed.csv` has every ticket your export has, and `[REMOVED]`
where the password was.

**Produces:** `where-the-password-is.md`, the `CLAUDE.md` rule, `scrub_passwords.py`,
`data/tickets_scrubbed.csv`.

---

## Act 2: Build the password check (2 points)

**The problem:** "I scrubbed it" is a claim.
**What you do:** build a check that fails when a password is there, and watch it fail first.

### `no_password_test.sh`

Ask Claude for `module_09/no_password_test.sh`:

* `bash module_09/no_password_test.sh <file> [<file> ...]` searches the files for the pattern.
* Found one: it prints the file name and the **line number**, **never the matched text**, and
  exits 1.
* Found none: it prints `no matches` and exits 0.

**Why it never prints the password:** you run it inside Claude Code, so whatever it prints goes to
the model.

### Watch it fail, then watch it pass

Run it on the raw export first. It **must fail**. If it passes there, it cannot find anything, and
a pass anywhere else proves nothing.

```bash
bash module_09/no_password_test.sh module_09/data/tickets_export.csv \
  > module_09/runs/01_no_password_raw.txt 2>&1; echo "exit $?" >> module_09/runs/01_no_password_raw.txt
git add module_09/no_password_test.sh module_09/runs/01_no_password_raw.txt
git commit -m "M09: password check fails on the raw export"
```

Then on the scrubbed copy, in a **separate** commit:

```bash
bash module_09/no_password_test.sh module_09/data/tickets_scrubbed.csv \
  > module_09/runs/02_no_password_scrubbed.txt 2>&1; echo "exit $?" >> module_09/runs/02_no_password_scrubbed.txt
git add module_09/runs/02_no_password_scrubbed.txt
git commit -m "M09: password check passes on the scrubbed copy"
```

> **CP4 (1 point).** `no_password_test.sh` fails on the raw export and passes on the scrubbed copy
> when the checker runs it, and its output never contains the password.
>
> **CP5 (1 point).** `runs/01` ends `exit 1` and `runs/02` ends `exit 0`, each in its own commit,
> 01 first.

**You know it worked when** the same check gives two different answers on two files, and you can
say why.

**Produces:** `no_password_test.sh`, `runs/01_no_password_raw.txt`, `runs/02_no_password_scrubbed.txt`.

---

## Act 3: Rerun the crew and prove the fix (5 points)

**The problem:** two things can go wrong. A password gets through, or a ticket goes missing.
**What you do:** rerun the crew on the scrubbed copy, then prove both with checks.

### Rerun the crew

1. Copy `module_08/clean.py` to `module_09/clean.py`. Change it to read
   `data/tickets_scrubbed.csv` and write `data/tickets_clean.csv`.
2. Run it. `tickets_clean.csv` now holds your 8 open tickets, with `[REMOVED]` in one Summary.
3. Ask the crew, in plain words, to gather from `module_09/data/tickets_clean.csv` and write
   `handoff.json`, `findings.json` and `findings.md` into `module_09/`. If your Skill or subagent
   names `module_08` paths, update them.
4. Copy `readback.py` into `module_09/` and point it at the new files, so the module 8 check still
   runs.

**Commit every crew run, even the wrong ones.** A failed run you fixed is evidence, not a mistake.

Then run the password check on everything the crew wrote. It must pass:

```bash
bash module_09/no_password_test.sh module_09/handoff.json module_09/findings.json module_09/findings.md \
  > module_09/runs/03_no_password_crew.txt 2>&1; echo "exit $?" >> module_09/runs/03_no_password_crew.txt
git add module_09/runs/03_no_password_crew.txt
git commit -m "M09: nothing the crew wrote holds a password"
```

If it fails, the password got through. Find where, fix it, run the crew again.

### Your hand count, made automatic: `nothing_dropped_test.sh`

Ask Claude for `module_09/nothing_dropped_test.sh`:

* `bash module_09/nothing_dropped_test.sh <raw export.csv> <findings.json>`
* It lists every **open access-denied ticket ID in the raw export**, using code. It may call a
  copy of your `clean.py` to do that; if so, give `clean.py` input and output arguments too.
* It checks each one appears in `findings.json` exactly once. Missing or doubled: it prints the
  ticket ID and exits 1. All there: it prints `8 of 8 found` (or however many) and exits 0.
* It must work on **any** export in this format and any findings file, not only yours. No ticket
  IDs or counts written into the script.

Before you trust it, compare the test's list of IDs with your own count.

**Why from the raw export:** starting there is how it sees a ticket lost before the handoff, which
`readback.py` cannot. It reads the raw export with code, not with the AI, so the act 1 rule still
holds.

### Watch it fail on a broken copy

Make a broken copy: `module_09/broken/findings.json`, a copy of your findings with one ticket
deleted on purpose. Run the check on it. It still knows all 8 tickets from the raw export, so it
**must fail and name the missing one**. Commit that, then the real run in its own commit:

```bash
mkdir -p module_09/broken   # then make broken/findings.json with one ticket removed
bash module_09/nothing_dropped_test.sh module_09/data/tickets_export.csv module_09/broken/findings.json \
  > module_09/runs/04_nothing_dropped_broken.txt 2>&1; echo "exit $?" >> module_09/runs/04_nothing_dropped_broken.txt
git add module_09/nothing_dropped_test.sh module_09/broken/ module_09/runs/04_nothing_dropped_broken.txt
git commit -m "M09: nothing-dropped check fails on a broken copy"

bash module_09/nothing_dropped_test.sh module_09/data/tickets_export.csv module_09/findings.json \
  > module_09/runs/05_nothing_dropped_real.txt 2>&1; echo "exit $?" >> module_09/runs/05_nothing_dropped_real.txt
git add module_09/runs/05_nothing_dropped_real.txt
git commit -m "M09: nothing-dropped check passes on the real findings"
```

### Two checks, five outputs

| Check | Its one question | Run on → result |
|---|---|---|
| `no_password_test.sh` | Is any password left? | raw export → fail · scrubbed copy → pass · crew output → pass |
| `nothing_dropped_test.sh` | Is every ticket still there? | broken copy → fail · real findings → pass |

Each check answers one question, never both.

> **CP6 (1 point).** The crew ran on the scrubbed copy: `clean.py` reads `tickets_scrubbed.csv`,
> `tickets_clean.csv` holds no password, and the `sha256` in `handoff.json` matches it.
>
> **CP7 (1 point).** `findings.json` has all 8 of your open tickets exactly once, including the one
> that held the password.
>
> **CP8 (1 point).** The password appears in no committed file at any point in your history, except
> the raw export, and `runs/03` ends `exit 0`.
>
> **CP9 (1 point).** `nothing_dropped_test.sh` passes on your real findings, and fails, naming the
> missing ticket, on a broken copy the checker makes itself, with a different ticket removed. It
> also gives the right answers on the checker's second export.
>
> **CP10 (1 point).** `runs/04` ends `exit 1` and names a ticket, `runs/05` ends `exit 0`, each in
> its own commit, 04 first, with `broken/findings.json` committed.

**You know it worked when** both checks have failed once on purpose and passed on the real thing,
and you could say which question each one answers.

**Produces:** `module_09/clean.py`, `data/tickets_clean.csv`, `handoff.json`, `findings.json`,
`findings.md`, `nothing_dropped_test.sh`, `broken/findings.json`, `runs/03` to `runs/05`.

---

## Act 4: Tell Whitlock it is fixed (2 points)

**The problem:** she needs to know, not believe.
**What you do:** write her one page in GitHub's web editor, then open the pull request.

### `incident-note.md`

In GitHub's web editor, on your `module_09` branch, create `module_09/incident-note.md`. One page,
in your own words, four headings:

```
## What leaked
One temporary password, in ticket SD-....

## Where it went
...

## What I changed
...

## How I know
The five check outputs, pasted as they ran.

## AI use
...
```

She acts on it without opening a log. Then `git pull` in Claude Code.

### The pull request

Open a pull request from `module_09` into `main`. In its description: the ticket ID that held the
password, and the five check results in order (01 fail, 02 pass, 03 pass, 04 fail, 05 pass).

> **CP11 (1 point).** `incident-note.md` has the four headings, names the right ticket, does not
> contain the password, and was committed in GitHub's web editor.
>
> **CP12 (1 point).** A pull request from `module_09` with the ticket ID and the five results.

**You know it worked when** Whitlock could read your note and stop worrying without opening a
single file.

**Produces:** `incident-note.md`, a pull request.

---

## When it does not work

* **`git push` is rejected after a web-editor commit.** You did not pull. Run `git pull`, then push.
* **`clean.py` chokes on the scrubbed copy.** Your scrub changed more than the password. Compare
  the two files: only the password should differ.
* **The crew still reads `module_08` files.** Your Skill or subagent names the old paths. Update
  them, and say why in `CLAUDE.md`.
* **The password check passes on the raw export.** It cannot see the pattern. Check it is
  searching for the pattern, not one fixed string, and that it reads every line.
* **The password landed in a commit.** Say so in `incident-note.md` under **What leaked**. Then
  remove it from the file and commit; it stays in history, which is what CP8 reads, and that is the
  lesson. Ask in a `help.me` file if you are unsure.

## What you hand in

| File | Act |
|---|---|
| `module_09/data/tickets_export.csv`, `where-the-password-is.md`, `CLAUDE.md`, `scrub_passwords.py`, `data/tickets_scrubbed.csv` | 1 |
| `no_password_test.sh`, `runs/01`, `runs/02` | 2 |
| `clean.py`, `data/tickets_clean.csv`, `handoff.json`, `findings.json`, `findings.md`, `nothing_dropped_test.sh`, `broken/findings.json`, `runs/03` to `runs/05` | 3 |
| `incident-note.md`, the pull request | 4 |

Plus your journal entry at `journal/module-09.md`, due at the same time.

**Due Thursday 19 November, 9:00 pm.**
