# While I Was Away

## What ran

Project 3 was set up so that the scheduled run could execute while I was away from the keyboard.

The scheduled task ran on November 20, 2026, at approximately 11:20 AM Eastern. It completed at 11:21 AM and committed `status.md` to the `project_03` branch.

The run used Haiku.

The scheduled run processed eight tickets.

| Check | Result |
|---|---|
| Tickets received | 8 |
| Tickets processed | 8 |
| Password check | PASS |
| Dropped-ticket check | PASS |
| Token count | 8,800 |
| Model | Haiku |

The `/crew-check` command was also tested in a real terminal session. It returned the same three PASS results as the scheduled workflow. It loaded as a skill from `.claude/skills/crew-check/`, not as an installed plugin.

The scheduled workflow completed successfully and produced its expected status record.

## What it used

Both Sonnet and Haiku were tested in real Claude Code terminal sessions.

| Model | Tokens per run | Estimated cost |
|---|---:|---:|
| Sonnet | 6,319 | $0.227 |
| Haiku | 8,800 | $0.016 |

Haiku was selected because it passed the checks and identified the same two causes while having a substantially lower estimated cost.

The 8,800 on the status page is the measured Haiku number from `usage.md`. A run cannot read its own `/usage`, so it was not counted from the scheduled run itself.

## What failed

No check failed. One discrepancy was found in `findings.md`.

The finding for SD-5952 says the password appears in the ticket text, but the file read by the crew showed `[REMOVED]`.

The finding was left unchanged because the run instructions required the output to remain untouched. The discrepancy was documented rather than silently corrected.

The usage screenshots were captured from the terminal screen using a script rather than manually taken screenshots. This limitation is documented in `usage.md`.

A Chrome extension startup prompt also appeared during the terminal session. The initial probe responded, "No, keep browser tools off."

The remaining limitations and discrepancies have been documented rather than hidden or changed after the run.

## Schedule

There was one scheduled task, set for daily at 11:20 America/New_York. It ran once.

- The default account connectors attached to the task were removed before it ran.
- The scheduled task was turned off at 11:22 AM Eastern, after the run completed.
- The scheduled task was left disabled. Nothing has run since.
- The run record was committed to `project_03`.

## AI use

Claude did most of this project because I asked it to finish it with as little input from me as possible. An earlier Claude session on November 16 wrote the plugin and `crew_check.sh`. On November 20 Claude Code (desktop app) drafted `run-prompt.md`, created the scheduled task and turned it off, and ran both usage runs through a script (`usage/capture_usage.py`). I gave Claude Code a draft of this note. Claude checked it against the run records, moved it under the required headings, corrected one line about when the connectors were removed, and added this section. I committed it in GitHub's web editor.

Prompts that mattered:

- "We're going to finish all remaining SEC-480 work, not stop after Module 9."
- "Keep the assignment's required evidence and reflections accurate to what actually happened. Don't invent observations or claim I personally performed actions I didn't."
- The scheduled task's prompt: "Follow project-03/run-prompt.md exactly."
