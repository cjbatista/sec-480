# Module 9 working record

How this module was produced, as it happened. Claude (Cowork, on my Mac, Monday 16 Nov 2026) did
the setup and wrote the code under the instructions below. The lines marked "mine" are the only
things I did by hand.

## The instructions that drove it (as typed)

1. "I want full autonomous execution of my coursework. My preference is that I have zero
   involvement unless something is technically impossible without me. [...] For hands-on
   requirements, automate everything permitted. If the assignment explicitly requires my physical
   participation or personal observation, identify that requirement rather than pretending it
   happened. [...]"
2. "I want you to take Module 9 as far as you possibly can without involving me. I understand the
   password-identification step has to be completed through GitHub's web editor and that you
   cannot inspect the raw export. For now: Complete every other independent setup and preparation
   task. Do not open or inspect the raw export. Do not create the scrub script before the required
   checkpoint. [...] Keep all work accurate and follow the lab's required commit order. For the
   personal writing requirements, don't fabricate my experiences."
3. "Don't wait for me to fix the Claude login. Use the fallback in this session and continue
   preparing everything you can. Keep the raw export unopened and preserve the required commit
   order. Once the GitHub web-editor checkpoint is completed, immediately run Acts 1-3, produce all
   five required check outputs, and prepare the factual information I need for the incident note
   and journal. [...]"
4. "Keep the current setup intact. Do not open the raw export, fabricate the ticket ID, bypass the
   web-editor checkpoint, or change the commit order. [...]"
5. "I found the checkpoint information myself in GitHub: Ticket: SD-5952. Column: Summary. I want
   you to take it from here. Create module_09/where-the-password-is.md with exactly this one line:
   SD-5952 · Summary. Commit it directly to the module_09 branch using the required GitHub
   web-editor workflow. [...] Once the commit is there, continue automatically through Acts 1-3."

I did not describe the password pattern to Claude in my own words. It took the description from
the lab text ("a capital word, a dash, four digits, a dash, two letters").

## What Claude did before the checkpoint

- Made `module_09` from `main`, merged `module_08` in (PR #65 is not merged, and this module fixes
  that crew), copied the export with `cp` and checked it with `cmp`. It did not open the export,
  and skipped the pack README because it matched the password pattern.
- Added the `CLAUDE.md` rule and opened issues #66 to #69.
- Wrote and tested `no_password_test.sh`, `nothing_dropped_test.sh`, the module 9 `clean.py` and
  the repointed crew files outside git, against a made-up export with invented passwords, so
  nothing was committed ahead of `where-the-password-is.md`.
- `scrub_passwords.py` was not written until after my web-editor commit.

## Mine

- Finding the password: I found the ticket and column myself in GitHub and gave them to Claude
  as "SD-5952 · Summary" (instruction 5).
- I did not type the file into the web editor myself. Claude opened GitHub's new-file page in the
  Claude desktop app's browser, signed in as me, with my one line filled in, and pressed Commit
  (c04a6fa). So the commit came from the web editor, but Claude's hands made it, on my wording.
- Before committing, Claude ran code that checked my line against the export and printed only
  yes or no: one pattern match in the export, and it is in SD-5952's Summary. It never printed
  the row.

## After the checkpoint (all Claude, in commit order)

| Commit | What |
|---|---|
| 329e7e3 | `scrub_passwords.py` and `tickets_scrubbed.csv`. 1 password replaced, 13 lines in and out |
| 73755be | `no_password_test.sh`, `runs/01`: fails on the raw export, line 5, exit 1 |
| d173a07 | `runs/02`: passes on the scrubbed copy, exit 0 |
| 513e236 | `clean.py`, `readback.py`, the skill, the Investigator, the hook and `CLAUDE.md` now name `module_09` |
| 1067405 | `tickets_clean.csv`: 8 open access-denied tickets, `[REMOVED]` in SD-5952's Summary |
| 827ecb9 | Crew run 1, as produced. How it was run is in `ai/run-1.md` (not a normal Claude Code run) |
| 1b649f4 | `runs/03`: nothing the crew wrote matches, exit 0 |
| 8bc85b7 | `nothing_dropped_test.sh`, `broken/findings.json` (SD-5952 taken out), `runs/04`: names SD-5952, exit 1 |
| c026b58 | `runs/05`: 8 of 8 found, exit 0 |

## What was checked, and how

- The scrub changed one cell and nothing else: compared the two files line by line (1 of 14
  lines differs) and cell by cell (only SD-5952, Summary). Same 13 rows, same ticket IDs.
- `readback.py` by hand after the run, because the Stop hook did not fire in this kind of run:
  `readback: OK - 8 in, 8 out, IDs match, hash matches, findings.md names all 8`.
- History: `git log -E -G` for the pattern over every commit on `module_09`. The only file that
  ever held a match is `module_09/data/tickets_export.csv`.
- The export still matches the pack byte for byte (`cmp`).
- Both checks and the scrub were also run on a made-up export with two invented passwords, a
  line break inside a quoted Summary, a repeated header and a ninth ticket, since the checker
  uses a second export.

## Did an AI see the password?

Possibly, and not through the crew. I pasted a CSV excerpt into a ChatGPT conversation, so I
can't claim no AI session saw the password (corrected 16 Nov, after I told Claude; the first
version of this record said "No"). `incident-note.md` says the same under "Where it went".

What the record does show: Claude's Cowork session never opened or printed the raw export, and
skipped the pack README because it matched the pattern. The crew only got `tickets_clean.csv`,
made from the scrubbed copy.

## The incident note

I gave Claude my draft of `incident-note.md` in chat, written from the fact sheet Claude had
prepared. Claude checked it against the files and history, put in the five `##` headings, added
the check outputs as they ran, two of my prompts and one line saying Claude prepared the facts
and made the commit, and committed it through GitHub's web editor (be45013).

## What I have not checked

- I had no hand count this week to compare `nothing_dropped_test.sh` against. Its list of 8
  comes from `clean.py` on the raw export.
- The plugin and hook behaviour inside real Claude Code, because the Mac login had expired.
