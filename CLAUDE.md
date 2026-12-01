# Crew rules

Standing rules for the module 8 access-denied ticket crew. Every rule ends with `why:` naming the
step in my crew plan it serves. The crew plan is `module_07/crew-plan.md` on branch `module_07`
(PR #58). I wrote it for the SD-4889 audit-log job, so each why says which part of that plan this
crew borrows.

- The Gatherer puts every open access-denied ticket into one file, `module_09/handoff.json`, and writes nothing else. why: crew-plan step 1, pull every item into one place, and the state lives in the repository.
- The receipt's `sha256` comes from running `sha256sum`, never typed by the model. why: crew-plan step 1 hands on something the next step can check by reference (`file:line` there, a hash here), not a summary.
- The Investigator reads `handoff.json` and `module_09/data/tickets_clean.csv` only, never the raw export. why: crew-plan steps 2 and 3 work from what step 1 gathered, not from the raw evidence again.
- The Investigator gives one verdict per ticket ID and never merges two tickets because they look alike. why: crew-plan step 2 gives a verdict per event.
- Two tickets share a cause only if both the share and the symptom match. why: crew-plan step 3, the avscan red herring was ruled out by checking two specifics, not by looking nearby.
- `findings.json` copies the receipt word for word, and `readback.py` runs on every stop through the hook and fails on any hash, count or ID mismatch, or if `findings.md` is missing or leaves out a ticket. why: crew-plan "where a handoff could drop work", details get left out at a handoff with no error, so code checks it, not the model's word.
- The session that calls the Investigator saves the `findings.md` text it returns, word for word, before stopping. why: crew-plan step 4 to 5 is the handoff I trust least, and in run 1 the subagent could not write the file, so nobody did.
- Every finding in `findings.md` names the ticket ID and the share. why: crew-plan step 4 to 5 is the handoff I trust least, because details get dropped in the write-up.
- A person approves `findings.md` before it reaches Whitlock, and the crew changes no permissions and closes no tickets. why: crew-plan step 4 and "what I am leaving out of module 8".
- Clean the export only with `module_09/clean.py`, which reads `module_09/data/tickets_scrubbed.csv`, never by hand or by an agent. why: not in my crew plan. The plan gave gathering to an agent (step 1); the real export showed filtering belongs to code (see `module_08/build-notes.md`).
- Never open `module_09/data/tickets_export.csv`, or the copy under `course/module_09/evidence/`. why: it can hold passwords; `scrub_passwords.py` removes them before any AI reads the file, and code (not a model) is the only thing that touches the raw export.
- This week's crew files live in `module_09/`: the skill, the Investigator, `readback.py` and the stop hook all name `module_09` paths, and `module_08/` stays as last week's record. why: the crew was still pointed at last week's files, and a run that reads `module_08` would report on the wrong export with every check passing.
- No check prints the text it matched: `no_password_test.sh` prints a file name and a line number only, and `clean.py` names a row number, never the row. why: checks run inside Claude Code, so whatever they print goes to the model.
