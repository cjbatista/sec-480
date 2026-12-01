# Crew plan: first AI pass on service-desk tickets

This is the plan for module 8, where I build this crew. It is written from my own Act 1 work on SD-4889, so I can start module 8 from it without rereading the lab.

| Step | Mode | Owner | Hands to next | State lives in |
|---|---|---|---|---|
| 1. Pull every `audit.log` line for `\\fs04\marketing\shared` into time order | on-the-files | agent | `timeline.md`, one event per line with `file:line` | the repository |
| 2. Match the 4670 permission-change event to the change tickets (CHG-9659) | on-the-files | agent | a verdict per event | `timeline.md` |
| 3. Rule out the thing that looks guilty (the 13:21 avscan-ronin reads) by event number and timing | on-the-files | agent | a ruled-out note with `file:line` | `timeline.md` |
| 4. Approve the cause before anything reaches the user | person | me | the approved finding | `finding.md` |
| 5. Draft the three-line ticket reply from the approved finding | chat | agent | three lines of text | the conversation, until I copy it out |

Modes are `chat`, `on-the-files`, or `person`.

## Where a handoff could drop work

The handoff I trust least is step 4 to step 5: the person reviewing the finding handing to the agent that writes the ticket reply. Important details like the change number, who made the change, and which permissions changed could get left out of the reply, which could cause confusion or lead to the wrong response being sent to the user.

## What would have caught today's red herring

Step 3. It checks the suspect against two specifics instead of the timing alone: the avscan-ronin lines are event 4663 (READ_DATA), not the 4670 (WRITE_DAC) that a permission change produces, and they are at 13:21, before the 13:32 change. A step that compares event number and time rules the scanner out instead of blaming it for being nearby.

## What I am leaving out of module 8, and why

I am not letting the crew make actual permission changes or close tickets on its own. Those decisions should stay with a real person, because a mistake could lock people out of important files or cause more problems for the company. The AI should help investigate and recommend, but a person approves the final actions.
