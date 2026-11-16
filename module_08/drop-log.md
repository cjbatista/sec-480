# Drop log

Claude Code wrote this log from the run records and our session, at my request. The quotes from my count are mine.

Two things to log. The awkward ticket, SD-5873, was never dropped by my crew, so its entry shows what
would have dropped it and why my build did not. Run 1 did drop something else: Whitlock's report,
`findings.md`, while every count check passed.

## SD-5873, the awkward ticket (never dropped)

1. **Which ticket.** SD-5873.
2. **Where it would have gone missing.** `clean.py`, if it filtered on Status = Open instead of the
   pack README's rule (open is anything not Closed or Resolved).
3. **Why.** From my count: "its status is Reopened rather than Open, meaning a literal Status = Open
   filter would miss it." It is also the only ticket on a different share. Raw line 11:

   ```
   SD-5873,2026-11-09 16:29,Rob Quist,Access denied,"Was fixed Monday, broken again: access denied on the finance projects share",\\fs10\finance\projects,Reopened
   ```
4. **How I noticed.** Counting by hand before any crew ran (`count.md`, commit 1c76f8f): "I counted
   every Access denied ticket whose status was not Closed or Resolved. I included Reopened."
5. **What in my build prevented it.** `clean.py` keeps a ticket unless its status is Closed or
   Resolved (`CLOSED_STATES`), and reads with `csv.reader`, so the quoted comma in its Summary does
   not shift the Status column. Since 5830703 it also stops on a shifted header or a row with the
   wrong number of fields instead of padding it. Both runs kept SD-5873: my count 8, `count_in` 8,
   `count_out` 8.

### Evidence: what would have lost it

```
$ grep -n "SD-5873" module_08/data/tickets_export.csv
11:SD-5873,2026-11-09 16:29,Rob Quist,Access denied,"Was fixed Monday, broken again: access denied on the finance projects share",\\fs10\finance\projects,Reopened

$ grep "Access denied" module_08/data/tickets_export.csv | grep -c ",Open"
7

$ python3 -c "naive filter: Category == Access denied and Status == Open"
7 ['SD-5131', 'SD-5157', 'SD-5542', 'SD-5338', 'SD-5213', 'SD-5497', 'SD-5992']

$ python3 -c "same rows, minus what clean.py kept"
kept by clean.py, lost by the naive filter: ['SD-5873']

$ python3 -c "split each line on commas, no csv module"   # rows whose quoted commas break the columns
[('SD-5131', 8, 'fields, expected 7'), ('SD-5157', 8, 'fields, expected 7'), ('SD-5338', 9, 'fields, expected 7'), ('SD-5932', 8, 'fields, expected 7'), ('SD-5873', 8, 'fields, expected 7')]
```

## Run 1: findings.md never written

1. **What went missing.** `module_08/findings.md`, the only file Whitlock reads. All 8 tickets were
   in `findings.json`.
2. **Where.** The Investigator subagent. The app blocked its write: "Subagents should return
   findings as text, not write report files". The calling session did not save the text either.
3. **Why it was easy to lose.** `readback.py` checked only `findings.json`, so it passed:
   `readback: OK - 8 in, 8 out, IDs match, hash matches` (hook log, 21:56:48Z).
4. **How I noticed.** `git status` after run 1 showed `handoff.json` and `findings.json` but no
   `findings.md` (commit 0937bd8, `ai/run-1.md`). I didn't catch it myself. The run 1 session
   reported that the write was blocked, and Claude Code committed run 1 as produced and told me. It's
   exactly the failure this module is about: every number agreed, readback said OK, and Whitlock
   would have gotten nothing to read.
5. **The fix.** 1f1d0dc: `readback.py` fails if `findings.md` is missing or does not name every
   receipt ID; the Investigator returns the text and a `CLAUDE.md` rule says the calling session
   saves it word for word. On run 1's output the new `readback.py` exits 1 (`cp7-break-test.md`).
   Re-run: b71566a, run 2: my count 8, `count_in` 8, `count_out` 8, same IDs, hash matches,
   `readback: OK ... findings.md names all 8` (hook log, 22:00:40Z).
