# Crew rules

Standing rules for the access-denied ticket crew. Every rule ends with `why:` pointing at a step
in `module_07/crew-plan.md`. If a line cannot name a step, it does not belong here.

- Clean `tickets_export.csv` only with `module_08/clean.py`, never by hand or by an agent. why: crew-plan step 1, gathering is code's job so it runs the same way every time and can be read.
- The Gatherer reads `module_08/data/tickets_clean.csv`, never the raw export. why: crew-plan step 1, the agent must not redo the cleaning differently.
- The Gatherer writes one file, `module_08/handoff.json`, with a receipt: source, the `sha256` from the `sha256sum` command, `count_in`, and the ticket IDs. why: crew-plan step 1 to 2, the state lives in one file I can check, because that handoff is the one I trust least.
- The Investigator reads `module_08/handoff.json` and `tickets_clean.csv` and nothing else from the Gatherer. why: crew-plan step 3, the handoff stays honest only if one file carries it.
- The Investigator echoes the receipt back verbatim in `findings.json` and writes `count_out` and the same IDs. why: crew-plan step 2, every claim has to be checkable against the handoff.
- `module_08/readback.py` runs on every stop via the hook and fails if `count_in != count_out` or the ID sets differ or the hash moved. why: crew-plan step 1 to 2 can drop a ticket with no error; the receipt is how I check instead of believing the report.
- A person approves `findings.md` before it reaches Whitlock. why: crew-plan step 4, approval stays a person's job.
