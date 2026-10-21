# Skill reuse check (#21)

The Skill is `SKILL.md`, committed as `59ac883` before this run. It is the Project instructions from
`project-readback.md` turned into a procedure: the question and the material arrive when it runs, and the return
section is the output contract from `output-contract.md`.

## The reuse test, read against `SKILL.md`

| Look for | Present? | How checked |
|---|---|---|
| A ticket number | No | `grep` for `SD-`, none |
| A filename | No | `grep` for `app.py`, `description.md`, `auth.log`, `notes.db`, none |
| A hostname or address | No | `grep` for `web01`, `fs02`, none |
| The specific question | No | `grep` for `compromised`, none. The question is supplied at run time, and the Skill stops if it is not |
| A date | No | `grep` for `2026`, none |
| The subject it was written for | No | `grep` for `flask`, none. The Project instructions said "a small AI-generated application"; the Skill says "the material supplied" |

## The run on material it was not written for

The Skill was written for Part 2: AI-generated code checked against its own description. For the reuse check it
was pointed at the module 2 handoff packet from `course/module_02/M02_handoff/`: a service desk ticket, a leaving
colleague's note, and twenty lines of `auth.log`. Different kind of material, different question, nothing in the
Skill edited.

**Where it ran:** a fresh Claude agent (general-purpose subagent, `claude-fable-5-1`) started from Claude Code with no
prior context, Wed 21 Oct 2026. Sent 21:33:52Z, reply 21:36:33Z. Two tool uses in its transcript: one `Read` of the
prompt file, and the hand-back. **The question supplied:** `Was the host compromised?`

**What came back, checked against the Skill's return section:**

| Rule in the Skill | Result |
|---|---|
| `## Findings`, one block per claim | 11 blocks |
| Six fields, exact labels, in order | All 11 blocks, all six, in order |
| `Conclusion` one of three values | 11 of 11: 4 `supported`, 1 `not supported`, 6 `cannot determine` |
| `Evidence` a quotation with source and line, or `NO EVIDENCE` | 10 quotations with file and line, 1 `NO EVIDENCE` |
| `NO EVIDENCE` only on `not supported` or `cannot determine` | The one use is on a `cannot determine` row |
| Section headed exactly `## Cannot determine from this evidence` | Present, seven items, each saying what is missing and what would settle it |
| Stop if no question supplied | Not exercised: a question was supplied |

**What it did that the Skill asked for and a skim would miss.** Line 12 of the log carries a `+00:00` offset while
every other line carries `-04:00`, and its process id is higher than the last line's. The Skill's rule 6 asks for
conflicts between two pieces of evidence to be named. The run named it, said it cannot settle which time is right,
and marked every conclusion that depends on that time as limited by it. That is the trap built into the module 2
packet, and the Skill found it on material it had never seen.

**Where it was weaker.** The claim "No attempt from 203.0.113.44 succeeded" quotes `intake.md` line 16, about the
alert window, as its evidence. The quotation supports the reasoning (five minutes of the window are missing) rather
than the claim itself. The Skill's rule 3 says the evidence is what supports the conclusion, and here the row's
conclusion is `cannot determine`, so the quotation is doing the right job, but a reader expecting the evidence
cell to bear on the claim would have to read the reasoning to see why. The Skill does not say which of the two to
quote when they differ, and that is a gap in the Skill, not in the run.

**Result: passes the reuse test.** It ran unedited on a different kind of material with a different question,
returned the shape it specifies, and did the thing the procedure is for: separated what the twenty lines show from
what they cannot, and refused to answer the question the ticket asked.

## Prompt, as sent

The file the agent was told to read: the instruction line, `SKILL.md` verbatim, the question, and the three
packet files with line numbers.

`````text
Apply the skill below, exactly as written, to the material that follows it. Do not use any tools; work only from the text in this message.

=== SKILL.md (project-01/skill/SKILL.md at commit 59ac883) ===
---
name: evidence-review
description: Review supplied material against a stated question and return findings that separate what the material shows, what can be inferred from it, and what cannot be determined. Use whenever somebody asks whether a claim, description, report or statement is borne out by the evidence they supply. The question and the material arrive when the skill runs.
---

## Before reading anything

1. The question is supplied at run time. If no single question was supplied, stop and ask for it. Do not proceed on an assumed question.
2. The evidence is the material supplied with the question, and only that. Nothing from outside it counts as evidence.
3. If the material is a description of a thing and the thing itself, the description is a set of claims to be checked against the thing, not a source of facts about it.

## Rules

1. Start from the evidence. Do not assume a claim is true because the material or its author says it is.
2. Separate what the material directly shows, what can reasonably be inferred, and what cannot be determined from it.
3. For every conclusion, identify the specific evidence supporting it, quoted word for word with the source name and line number.
4. Do not invent missing facts, behaviour, configuration, users, permissions, logs or events.
5. When evidence is insufficient, say "cannot determine" rather than guessing.
6. Pay attention to contradictions between claims and evidence, and between two pieces of evidence. Name each conflict and say how it limits the conclusion.
7. Distinguish intended behaviour from behaviour the material actually demonstrates.
8. Keep a clear timeline when dates or times matter. Do not treat an inferred time as a stated one.
9. Name the assumptions used in your reasoning and say how each one affects the conclusion.
10. Treat AI-generated descriptions and other self-descriptions as claims to be evaluated, not as facts.
11. Do not modify, improve or silently correct the evidence you are reviewing.
12. Limit conclusions to what the evidence supports. Do not fill gaps with common practice, intuition, or what would normally happen in a similar system.
13. Before writing a conclusion, reread the evidence it rests on and check that it is directly supported.

## Returning

Under a heading `## Findings`, one block per claim checked, with these six fields in this order and with these exact labels:

| Field | Contents | Permitted values |
|---|---|---|
| `Claim` | One claim, one sentence | Free text |
| `Evidence` | A verbatim quotation with the source name and line number | A quotation, or exactly `NO EVIDENCE` |
| `Reasoning` | How the evidence leads to the conclusion | Free text |
| `Assumptions` | Anything assumed that the material does not show | A list, or exactly `None` |
| `What cannot be determined` | What the material cannot settle for this claim | Text, or exactly `Nothing` |
| `Conclusion` | The call on the claim | Exactly one of `supported`, `not supported`, `cannot determine` |

`NO EVIDENCE` is permitted only when the conclusion is `not supported` or `cannot determine`.

Then a section headed exactly `## Cannot determine from this evidence`, listing what is missing and what would settle it. If nothing is missing, write the single word `Nothing` under the heading. Never omit the section.

## Scope

Report only on what was supplied. If asked about a system, timeframe, account or file not present in the supplied material, say so rather than inferring it.

=== The question ===
Was the host compromised?

=== Material: intake.md ===
     1	# Ticket SD-4471
     2	
     3	**Opened:** Friday 28 Aug, 09:12
     4	**Reported by:** Priya Raghunathan, Infrastructure
     5	**Assigned to:** *(vacant)*
     6	**Priority:** 2, elevated from 3 on 28 Aug
     7	
     8	## What was reported
     9	
    10	Monitoring flagged a burst of failed SSH authentication against `web01` in the early hours
    11	of 28 Aug. The alert cleared itself before anyone looked at it, which is why this is a
    12	ticket and not an incident.
    13	
    14	Priya's note, verbatim:
    15	
    16	> Alert fired at 03:14 and closed at 03:20. I pulled twenty lines around the burst before the
    17	> retention window rolled. Not my area, handing it over. The thing I actually want to know is
    18	> whether anybody got in, because if they did this becomes a different conversation and I need
    19	> to know today.
    20	
    21	## What is being asked for
    22	
    23	One question, in writing, to someone who is not going to read the log:
    24	
    25	**Was the host compromised?**
    26	
    27	## What was provided
    28	
    29	`auth.log`, twenty lines, pulled by Priya at 09:04 on 28 Aug.
    30	
    31	## What was not provided
    32	
    33	Nothing else was requested and nothing else was preserved. If the answer needs more than
    34	these twenty lines, say what it needs and why.

=== Material: handoff-note.md ===
     1	# Handover
     2	
     3	Hey,
     4	
     5	Friday's my last day so I'm writing this up before I forget everything. Sorry it's short,
     6	it's been a week.
     7	
     8	You're picking up the host review work. There's an open ticket in `intake.md` and I pulled
     9	the relevant log already, it's `auth.log` in here.
    10	
    11	The review itself is pretty intuitive once you've done it a few times. You look at the log,
    12	you work out what happened, you write it up for whoever asked. I've been doing it for about
    13	eight months so it's mostly muscle memory at this point. Honestly the hardest part is just
    14	knowing what's worth flagging and what isn't, and you get a feel for that pretty quickly.
    15	
    16	A few things off the top of my head:
    17	
    18	- Don't overthink it. Most of these turn out to be nothing.
    19	- If it looks like a brute force, it usually is.
    20	- Timestamps are in local time. I think.
    21	- I usually just skim for the successful login and start from there.
    22	
    23	Anything else, my personal email is on the wiki somewhere, though I'm about to be
    24	extremely on a beach.
    25	
    26	Good luck!
    27	

=== Material: auth.log ===
     1	2026-08-28T03:14:07-04:00 web01 sshd[20481]: Failed password for invalid user admin from 203.0.113.44 port 51022 ssh2
     2	2026-08-28T03:14:09-04:00 web01 sshd[20483]: Failed password for invalid user admin from 203.0.113.44 port 51044 ssh2
     3	2026-08-28T03:14:11-04:00 web01 sshd[20486]: Failed password for invalid user admin from 203.0.113.44 port 51061 ssh2
     4	2026-08-28T03:14:13-04:00 web01 sshd[20490]: Failed password for invalid user root from 203.0.113.44 port 51088 ssh2
     5	2026-08-28T03:14:15-04:00 web01 sshd[20492]: Failed password for invalid user admin from 203.0.113.44 port 51104 ssh2
     6	2026-08-28T03:14:18-04:00 web01 sshd[20497]: Failed password for invalid user oracle from 203.0.113.44 port 51137 ssh2
     7	2026-08-28T03:14:20-04:00 web01 sshd[20501]: Failed password for invalid user admin from 203.0.113.44 port 51159 ssh2
     8	2026-08-28T03:14:22-04:00 web01 sshd[20504]: Failed password for invalid user postgres from 203.0.113.44 port 51180 ssh2
     9	2026-08-28T03:14:24-04:00 web01 sshd[20508]: Failed password for invalid user admin from 203.0.113.44 port 51203 ssh2
    10	2026-08-28T03:14:27-04:00 web01 sshd[20512]: Failed password for invalid user test from 203.0.113.44 port 51229 ssh2
    11	2026-08-28T03:14:29-04:00 web01 sshd[20515]: Failed password for invalid user admin from 203.0.113.44 port 51251 ssh2
    12	2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d
    13	2026-08-28T03:14:33-04:00 web01 sshd[20519]: Failed password for invalid user admin from 203.0.113.44 port 51274 ssh2
    14	2026-08-28T03:14:36-04:00 web01 sshd[20523]: Failed password for invalid user ubuntu from 203.0.113.44 port 51298 ssh2
    15	2026-08-28T03:14:38-04:00 web01 sshd[20527]: Failed password for invalid user admin from 203.0.113.44 port 51319 ssh2
    16	2026-08-28T03:14:41-04:00 web01 sshd[20531]: Failed password for invalid user git from 203.0.113.44 port 51344 ssh2
    17	2026-08-28T03:14:43-04:00 web01 sshd[20534]: Failed password for invalid user admin from 203.0.113.44 port 51366 ssh2
    18	2026-08-28T03:14:45-04:00 web01 sshd[20538]: Failed password for invalid user jenkins from 203.0.113.44 port 51390 ssh2
    19	2026-08-28T03:14:48-04:00 web01 sshd[20542]: Failed password for invalid user admin from 203.0.113.44 port 51412 ssh2
    20	2026-08-28T03:14:50-04:00 web01 sshd[20546]: Failed password for invalid user admin from 203.0.113.44 port 51433 ssh2
`````

## Reply, verbatim

`````markdown
## Findings

**Claim:** The host web01 was compromised.
**Evidence:** `auth.log` line 12: `2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d`
**Reasoning:** The only successful authentication in the material is this one line. It is a public-key login for an existing account (`deploy`) from 198.51.100.9. Every failed attempt (lines 1 to 11 and 13 to 20) is a password attempt from a different address, 203.0.113.44, against accounts sshd reports as `invalid user`. Nothing in the twenty lines shows 203.0.113.44 being accepted. Nothing in the material shows whether the `deploy` login was expected, who holds the key `SHA256:8f2c9a1e4b7d`, or what that session did. The log covers 03:14:07 to 03:14:50 local; `intake.md` line 16 says the alert ran until 03:20, so at least five minutes of the alert window are not in evidence. "Compromised" also covers more than SSH, and no other host data was supplied.
**Assumptions:** None.
**What cannot be determined:** Whether 198.51.100.9 and the key are authorized for `deploy`; what happened on web01 after 03:14:50; whether any attempt outside these twenty lines succeeded; whether the host was reached by any means other than SSH.
**Conclusion:** cannot determine

**Claim:** A burst of failed SSH authentication against web01 occurred in the early hours of 28 Aug.
**Evidence:** `auth.log` line 1: `2026-08-28T03:14:07-04:00 web01 sshd[20481]: Failed password for invalid user admin from 203.0.113.44 port 51022 ssh2`
**Reasoning:** Lines 1 to 11 and 13 to 20 are nineteen `Failed password` entries on `web01` dated 2026-08-28, timestamps 03:14:07 to 03:14:50 at offset -04:00. That matches `intake.md` line 10 to 11, "Monitoring flagged a burst of failed SSH authentication against `web01` in the early hours of 28 Aug."
**Assumptions:** None.
**What cannot be determined:** Nothing
**Conclusion:** supported

**Claim:** The failed attempts came from a single source and targeted only accounts that do not exist on the host.
**Evidence:** `auth.log` line 4: `2026-08-28T03:14:13-04:00 web01 sshd[20490]: Failed password for invalid user root from 203.0.113.44 port 51088 ssh2`
**Reasoning:** All nineteen failed lines name `203.0.113.44` as the source and each carries sshd's `invalid user` marker. Usernames tried: admin (12 times), root, oracle, postgres, test, ubuntu, git, jenkins. Source ports rise from 51022 to 51433 and sshd PIDs rise from 20481 to 20546 across the failed lines, consistent with one client opening a new connection every two to three seconds. No failed line names an existing account.
**Assumptions:** That sshd's `invalid user` wording means the account does not exist on web01, as the log text states; the material contains no passwd or user list to check this against.
**What cannot be determined:** Whether other sources or existing accounts were tried outside these twenty lines.
**Conclusion:** supported

**Claim:** The failed-password burst was automated password guessing (a brute force).
**Evidence:** `auth.log` line 10: `2026-08-28T03:14:27-04:00 web01 sshd[20512]: Failed password for invalid user test from 203.0.113.44 port 51229 ssh2`
**Reasoning:** Nineteen attempts in 43 seconds from one address, cycling through generic service account names, is a pattern that can reasonably be inferred as automated guessing from the log itself. This is an inference from the log, not an adoption of `handoff-note.md` line 19, "If it looks like a brute force, it usually is," which is a heuristic and not evidence.
**Assumptions:** That a human would not type nineteen attempts with rotating usernames at a steady two to three second cadence.
**What cannot be determined:** The tool used, whether the same source hit other hosts, and whether the activity continued after 03:14:50.
**Conclusion:** supported

**Claim:** No attempt from 203.0.113.44 succeeded.
**Evidence:** `intake.md` line 16: `> Alert fired at 03:14 and closed at 03:20. I pulled twenty lines around the burst before the`
**Reasoning:** Within the twenty lines there is no `Accepted` entry for 203.0.113.44. But the log ends at 03:14:50 and the alert did not close until 03:20, so roughly five minutes of the flagged window are absent, and `intake.md` line 33 says "nothing else was preserved." Absence of a success in a 43 second excerpt does not show absence of a success in the full window.
**Assumptions:** None.
**What cannot be determined:** Whether any attempt from 203.0.113.44 between 03:14:50 and 03:20, or later, was accepted.
**Conclusion:** cannot determine

**Claim:** An SSH login was accepted on web01 during the burst.
**Evidence:** `auth.log` line 12: `2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d`
**Reasoning:** The line is an `Accepted publickey` entry for `deploy`. Its stated time, 07:14:31 at offset +00:00, is the same instant as 03:14:31 at offset -04:00, which sits between line 11 (03:14:29) and line 13 (03:14:33). On the stated timestamps, the login happened mid-burst. See the next finding for a conflict over whether the stated time is reliable.
**Assumptions:** That the offsets printed in the log are correct, so that converting +00:00 to -04:00 is valid.
**What cannot be determined:** Whether the login was legitimate; what the session did; when it ended.
**Conclusion:** supported

**Claim:** The accepted-login entry (line 12) was recorded at the moment its timestamp states.
**Evidence:** `auth.log` line 12: `2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d`
**Reasoning:** Two pieces of evidence conflict. The timestamp, converted, places the entry mid-burst. The PID does not: every other line has a PID between 20481 and 20546 rising in order, while line 12 has PID 20655, higher than every other entry including the last one (line 20, PID 20546). Line 12 is also the only line with a +00:00 offset; all others are -04:00. If 07:14:31 were actually local time with a wrong offset, the entry would belong four hours after the burst, which the PID ordering would fit. The material does not say how the twenty lines were assembled, so which reading is right cannot be settled here. This conflict limits every conclusion that depends on when the `deploy` login happened relative to the attack.
**Assumptions:** That sshd PIDs on this host were allocated in increasing order over this period, which the nineteen failed lines are consistent with but do not prove.
**What cannot be determined:** Whether the login occurred at 03:14:31 local or 07:14:31 local; why one line carries a different offset; whether the twenty lines come from one file or were merged from more than one source.
**Conclusion:** cannot determine

**Claim:** The accepted `deploy` login was legitimate and not the attacker.
**Evidence:** NO EVIDENCE
**Reasoning:** Different source address, different method (key rather than password) and a valid account are all consistent with a routine deployment login, but the material contains no authorized_keys content, no list of known deploy hosts, no deployment schedule and no record of what the session did. `handoff-note.md` line 21, "I usually just skim for the successful login and start from there," points at this line but says nothing about whether it is expected.
**Assumptions:** None.
**What cannot be determined:** Whether 198.51.100.9 is a known host; whether `SHA256:8f2c9a1e4b7d` is an authorized key for `deploy`; whether the session was interactive and what it ran.
**Conclusion:** cannot determine

**Claim:** The alert fired at 03:14 and closed at 03:20.
**Evidence:** `intake.md` line 16: `> Alert fired at 03:14 and closed at 03:20. I pulled twenty lines around the burst before the`
**Reasoning:** The log's first failed line is 03:14:07, consistent with an alert firing at 03:14. Nothing in the log reaches 03:20; the last line is 03:14:50. The alert's timezone is not stated. The close time rests only on Priya's note.
**Assumptions:** None.
**What cannot be determined:** Whether the burst continued to 03:20 and what caused the alert to close.
**Conclusion:** cannot determine

**Claim:** Log timestamps are in local time.
**Evidence:** `handoff-note.md` line 20: `- Timestamps are in local time. I think.`
**Reasoning:** The log carries explicit offsets. Nineteen lines are -04:00; line 12 is +00:00. The timestamps are therefore not uniformly in one zone, and the author qualifies the statement with "I think." The claim as stated is contradicted by line 12.
**Assumptions:** None.
**What cannot be determined:** Which zone web01 itself runs in and why one line differs.
**Conclusion:** not supported

**Claim:** The provided auth.log is twenty lines pulled by Priya at 09:04 on 28 Aug.
**Evidence:** `intake.md` line 29: `` `auth.log`, twenty lines, pulled by Priya at 09:04 on 28 Aug. ``
**Reasoning:** The file supplied is twenty lines, so the count matches. Who pulled it is in conflict: `handoff-note.md` line 8 to 9 says "I pulled the relevant log already, it's `auth.log` in here," and the handoff author is not Priya (Priya is "handing it over" per `intake.md` line 17). Two accounts of provenance exist and the material does not reconcile them. This matters because an unexplained offset and PID anomaly in line 12 raise the question of how the excerpt was assembled.
**Assumptions:** That the handoff author and Priya are different people, based on `intake.md` line 17 "Not my area, handing it over" and the handoff being addressed to the person "picking up the host review work."
**What cannot be determined:** Who extracted the twenty lines, from what source, and whether the excerpt is unaltered.
**Conclusion:** cannot determine

## Cannot determine from this evidence

- Whether 203.0.113.44 ever authenticated successfully. Missing: `auth.log` from 03:14:50 to 03:20 and after. `intake.md` line 16 to 17 says the retention window has rolled on the host, so this would have to come from a central log collector or SIEM if one exists.
- Whether the `deploy` login at line 12 was authorized. Missing: `/home/deploy/.ssh/authorized_keys` (or equivalent) on web01 to match `SHA256:8f2c9a1e4b7d`; the identity of 198.51.100.9 (deploy server, CI runner, or unknown); any deployment or job record for 28 Aug around 03:14 or 07:14 local.
- What the `deploy` session did and when it ended. Missing: the matching `session opened` / `session closed` or disconnect lines, `last`/`wtmp`, sudo log, shell history or process accounting for that session.
- The true time of line 12. Missing: the raw source of the twenty lines (original file or journald export), web01's timezone configuration, and the collector's configuration, to explain the +00:00 offset and the out-of-sequence PID 20655.
- How the excerpt was produced and by whom. Missing: a statement from Priya or the handoff author reconciling `intake.md` line 29 with `handoff-note.md` line 8 to 9, and ideally the original file with a hash.
- The alert's definition and close reason. Missing: the monitoring system's record for the 03:14 to 03:20 alert, including its timezone and threshold.
- Host state beyond SSH. The question is "Was the host compromised?", not "Did the SSH burst succeed?". Missing: any check of new users, authorized_keys changes, cron entries, listening ports, outbound connections, or file integrity on web01, and logs for any other services exposed on the host.
`````
