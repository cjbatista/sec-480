# Run prompt: the crew while Whitlock is away

Route: scheduled
Scheduled: daily 11:20 America/New_York

The scheduled task's whole prompt is: `Follow project-03/run-prompt.md exactly.`

## What the run does, in this order

1. Work on the branch `project_03`: `git fetch origin && git switch project_03 && git pull`. Everything below happens on that branch.
2. Run `python3 module_09/clean.py`. It reads `module_09/data/tickets_scrubbed.csv` and writes `module_09/data/tickets_clean.csv`.
3. Run the crew the way `CLAUDE.md` says: gather the open tickets from `module_09/data/tickets_clean.csv` into `module_09/handoff.json`, hand them to the investigator, and save `module_09/findings.json` and `module_09/findings.md`.
4. Run `/crew-check` (`bash .claude/skills/crew-check/crew_check.sh`) and keep its three lines.
5. Write `project-03/status.md` with `bash project-03/write_status.sh 8800 haiku`. Do not type the page by hand. The tokens and model are the haiku row in `project-03/usage.md`, because a run can't read its own `/usage`.
6. Commit `module_09/handoff.json`, `module_09/findings.json`, `module_09/findings.md`, `module_09/data/tickets_clean.csv`, `module_09/readback-hook.log` if it changed, and `project-03/status.md`, with the message `P3 run: status.md written by the run`. Push to `project_03`. Not to `main`, not to a new branch.

## What the run never does

- Open `module_09/data/tickets_export.csv` or the copy under `course/module_09/evidence/`. Only the checks' own code reads the raw export.
- Edit a check: `crew_check.sh`, `no_password_test.sh`, `nothing_dropped_test.sh`, `readback.py`, `clean.py`, `scrub_passwords.py`, `write_status.sh`.
- Edit a finding after the crew wrote it.
- Change permissions, close tickets, or touch anything outside `module_09/` and `project-03/status.md`.

## If `/crew-check` says FAIL

Still run step 5 so `status.md` says FAIL, commit and push it, and stop. No fixing, no rerun.
