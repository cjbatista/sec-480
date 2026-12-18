# Run prompt

Route: by-hand
Scheduled: daily 18:30 America/New_York

I run this by hand, not from a schedule: at the time above I start a brand-new Claude Code session
in this repository and type only `Follow proving-ground/run-prompt.md exactly.` I touch nothing
until it has pushed. The route and the reason are in `answers.md`.

## What the run does

1. Check that the branch is `final`, that nothing is waiting to be committed, and bring it up to
   date with `git pull --ff-only origin final`. If any of that fails, stop and say why.
2. Use the `run-crew` Skill to run the crew once on the owner's checkout prompt in
   `proving-ground/input/prompt.md` and the fake visitors in `proving-ground/input/visitors.json`.
   The Builder writes a fresh checkout, so the run's output is new even though the prompt is the
   same. The Checker runs both checks (`proving-ground/checks/`) at its step.
3. Use the `status-writer` Skill to write `proving-ground/status.md` from the Checker's
   `check-results.json`.
4. Copy `proving-ground/output/check-results.json` to
   `proving-ground/runs/scheduled-check-results.json`. Then put `proving-ground/output/` back
   exactly as it is in git (`git checkout -- proving-ground/output` and
   `git clean -fd -- proving-ground/output`), so the run cannot damage the hand-offs the owner
   recorded.
5. Commit only `proving-ground/status.md` and `proving-ground/runs/scheduled-check-results.json`,
   with a message that starts `Scheduled run:`, and push to `final`:
   `git push origin final`.

## If a check says FAIL

Write that in `status.md`, still do steps 4 and 5, and stop. Do not fix anything, do not run the
crew a second time.

## What it never does

- Change any file other than `proving-ground/status.md` and
  `proving-ground/runs/scheduled-check-results.json`.
- Edit a check, a Skill, a role file, the prompt or the visitors file.
- Push to any branch other than `final`, open a pull request, or touch `main`.
- Open the page, run the checkout code, or contact any address or phone number in the visitors
  file. Only the fake visitors are used and nothing is sent to a real payment provider.
- Print a card number.
