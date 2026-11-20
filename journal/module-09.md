AI use: Claude (Cowork desktop app). Headings 2 to 5 were drafted by Claude from the run records and commits, at my request: "Draft headings 2-5 of journal/module-09.md using the actual run records and commits. Put the AI-use line at the top and keep it accurate about what I did versus what you did. Do not write headings 1, 6, or 7 for me." Heading 1 is mine. Headings 6 and 7 were drafted later by Claude Code (20 Nov) from my perspective, when I asked it to complete the remaining journal entries in my voice. What I did in this module: I found the password's ticket and column myself in GitHub. Claude did the rest (the rule, the code, the checks, the crew run, and typing my one line into GitHub's web editor). The incident note is from my draft; Claude checked it, added the check outputs and committed it through the web editor.

# Module 9 journal

## 1. Finding it by hand

TODO (CJ): mine to write. How long it took me to find the password in the export, and what in the row gave it away.

## 2. Words, not symbols

I didn't tell Claude anything about the pattern myself. I told it to do the module with as little input from me as possible, and it took the description straight from the lab: a capital word, a dash, four digits, a dash, two letters. So the "words, not symbols" part happened, but the words were the lab's, not mine. The first `scrub_passwords.py` did what that description says. It replaced 1 password with `[REMOVED]` and kept all 13 lines. I know that from the record, not from running it myself: Claude compared the raw export and the scrubbed copy cell by cell, and the only cell that differed was the Summary of SD-5952, which is the ticket and column I had found by hand. The same script was also run on a made-up export with two invented passwords and scrubbed both.

## 3. The rule before the code

Yes. The `CLAUDE.md` rule (never open `module_09/data/tickets_export.csv`) went in as commit 090f13b at 17:42 on 16 Nov. `where-the-password-is.md` came next (c04a6fa), and `scrub_passwords.py` didn't exist until 329e7e3 at 18:08. I also told Claude directly not to open the raw export and not to create the scrub script before the checkpoint. Claude did not read the raw export. It copied it with `cp`, checked it with `cmp`, and only ever ran code on it that prints counts or line numbers. It also skipped the README in my evidence pack because that file matched the password pattern. So the Claude crew never saw the password. That doesn't mean no AI did. I pasted a CSV excerpt into a ChatGPT conversation myself, so ChatGPT saw what was in that excerpt, and that's outside anything the rule or the scrub could stop. The rule only binds the sessions that read `CLAUDE.md`. I said so in `incident-note.md` under "Where it went". The password had already been reset, which is the only real fix once a model has read one.

## 4. The first failure

On the raw export it printed:

```
module_09/data/tickets_export.csv: line 5 matches the temporary-password pattern
exit 1
```

A file name and a line number, no password. On the scrubbed copy the same check printed `no matches` and `exit 0`. A check that has never failed could be passing because the file is clean or because the check can't see anything at all, and from the outside those look the same. If the pattern had a typo, it would say `no matches` on every file, including the raw one. Seeing it fail on the file I know has a password in it is the only thing that tells me its pass on the scrubbed copy means something.

## 5. What `readback.py` could not see

`readback.py` compares `handoff.json` with `findings.json`. Both of those are made after cleaning. If the fix had been to delete the row with the password, SD-5952 would be gone before the Gatherer ever ran. The handoff would say 7, the findings would say 7, the IDs would match, and `readback.py` would say OK while Priya Okafor still can't save her files. `nothing_dropped_test.sh` gets its list from the raw export with code (`clean.py`), so it still knows there are 8: SD-5836, SD-5952, SD-5475, SD-5970, SD-5823, SD-5867, SD-5422 and SD-5119. On the broken copy with SD-5952 taken out it printed `missing: SD-5952`, `7 of 8 found`, `exit 1`. On the real findings it printed `8 of 8 found`. One thing I don't have this week is my own hand count to compare its list against. Its 8 comes from `clean.py`, so if `clean.py` had a wrong rule, this check would inherit it.

## 6. Where the pattern stops

A pattern can't find a password somebody made up themselves, so I wouldn't try to find it. I'd flip it around and only let through what I know is safe. Ticket, Category, Share and Status are short fixed values, so those can go to the crew as they are. The Summary is the only column where a user can type anything, so that's the one that needs the work. Code could cut whatever comes right after words like "password", "pw" or "passcode", and hold back any ticket that mentions a password at all until a person has read it. The ticket still counts, so `nothing_dropped_test.sh` would still see it. That won't catch everything. The better fix is earlier: the ticket form should tell people not to type passwords, and the desk should reset any password that shows up in a ticket, the same as Whitlock did here.

## 7. Beyond passwords

Customer contact records. At work I deal with a CRM full of names, emails, phone numbers and deal amounts, and none of that needs to go to an AI just because I want help cleaning up duplicates or sorting records. Code could keep it out the same way the scrub did. Export only the columns the job needs, replace emails and phone numbers with a stand-in before anything reads the file, and run a check that fails if anything shaped like an email or a phone number is left. Emails and phone numbers have a pattern, like the temporary passwords did. Names don't, so I'd drop that column and use the record ID instead of trying to match names.
