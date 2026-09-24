# Module 2: working

This is the process record for every module 2 file, per `course/showing-your-work.md`: the prompts,
what came back, what I verified and how, and what changed and why. All of it was done on
23 Sep 2026, between about 8:35 pm and 9:30 pm, in Claude Code in the Claude desktop app on my
Windows PC, with the repository cloned at `C:\Users\kseem\sec-480` on branch `module_02`.

## Setup

```bash
git switch -c module_02
mkdir -p module_02
```

`process.md` started as the lab's template, with instructions 1 to 3 copied exactly and 4 and 5
left as `[yours]`.

## My prompts, verbatim, in order

Message that started module 2:

```
Approved.

The Q1–Q3 judgments accurately represent my understanding, and I'm okay with keeping the two clearly labeled INFERENCE paragraphs.

Commit and push Module 1.

After the push is verified, move directly into Module 2 and begin with the full Module 2 requirements before executing the first task. Keep the completion checklist updated and continue working through it without stopping for unnecessary confirmations.
```

The six interview answers are verbatim in `interview-session.md`.

Choosing instructions 4 and 5 from the three candidates Claude drafted from my answers:

```
A and B.

Keep the wording as written. Both match how I described my review process during the interview, and I want to keep C as a possible amendment later if the analysis shows that it is needed.
```

My act 3 judgments, in reply to the six questions listed under act 3 below:

```
1. No. Since every failure says "invalid user," those usernames did not exist on the system, so having the correct password for those nonexistent accounts would not make the login succeed.
2. I don't know. The log only shows what happened through the last recorded entry.
3. The log shows a fingerprint value, but nothing in these 20 lines explicitly says that it is incomplete or cut off.
4. not treat it as proof
5. Those are inferences. The log shows login attempts and activity
6. No. They are related but not exactly the same question. The original asks whether the host was compromised, while the rewritten question limits the evidence to whether this particular log is compromised
```

Confirming a wording change and choosing the amendments:

```
The wording check is correct. I meant "whether this log shows that the host was compromised."

For the process amendment, choose all three: C, D, and E.

Keep the wording as written.

I want C because the log doesn't establish who the person behind an account or IP is or their intent.

I want D because outside knowledge needs to be explicitly identified and labeled as an inference instead of being presented as something the log itself says.

I want E because the original question should not be silently narrowed or reframed into a question the evidence can answer.

Keep the cost lines for all three so the tradeoffs are documented.
```

The finding, instruction 8, and journal 2:

```
1. Finding: OK. Keep it as drafted.
2. Open gap: Make it Instruction 8. Keep the wording and cost line as written.
3. Journal 2:

a. The process makes the reviewer preserve the original question, separate evidence from inference, identify actors only as the evidence supports, and explain what event fields mean. The interview helped me recognize that I had been doing some of this implicitly.
b. The unsupported "fingerprint cut off" claim relied on outside knowledge, not the log. The six questions helped point me toward it, and I may not have found it without them.
c. C, D, and E weren't explicit before because I was applying those checks informally. They now add wording checks, inference labels, and an explicit question check on every review.
d. I couldn't establish from the evidence whether the host was actually compromised.
e. The new finding is a concise handover based on the conclusions. It leaves out the tool and log references, so the underlying evidence and critique are still needed.
Proceed to the final approval step.
```

## Act 1: `interview-session.md` and `process.md`

- **Claude produced:** six questions, asked one at a time. When my answer to Q2 ended in a trailing comma,
  it asked whether I had been cut off. After the interview it drafted three candidate instructions (A, B, C)
  in the lab's checkable form, each tied to the answers it came from.
- **What I decided:** A became instruction 4 and B became 5, wording unchanged. I held C back on purpose as a
  possible act 3 amendment.
- **Checked against the lab's standard,** "Someone else could follow your process, and you could tell from their
  output whether they had": each instruction names something whose presence or absence in an output can be
  seen. That is three fields plus match or no match for 4, and a stated time zone plus a list of offsets for 5.

## Act 2: `analysis-session.md`

- **Fresh context:** a separate Claude agent, started with no conversation history. The prompt was the process,
  the log and the ticket's question, verbatim, with nothing steering the conclusion. It is saved in full in
  `analysis-session.md`.
- **Why "use only what is in this message":** without it, a Claude Code agent could have opened the lab file and
  read Joe's hints. A fresh claude.ai chat could only have seen what I pasted. The run reported 0 tool uses,
  which is how I know it complied.
- **Usage limit:** not hit.
- **No verdict** was taken from act 2, per the lab.

## Act 3: `critique.md` and the amended `process.md`

**Verified before judging.** I did not take any count from the analysis on trust:

```bash
wc -l < auth.log                          # 20
grep -c 'Failed password' auth.log        # 19
grep -c 'Accepted' auth.log               # 1
grep -c 'invalid user' auth.log           # 19
grep -o 'invalid user [a-z]*' auth.log | awk '{print $3}' | sort | uniq -c
#   12 admin, 1 each: ubuntu test root postgres oracle jenkins git
grep 'Failed' auth.log | grep -o 'from [0-9.]*' | sort -u       # from 203.0.113.44 (one address)
grep 'Failed' auth.log | grep -o 'port [0-9]*' | sort -u | wc -l # 19 distinct ports
# offsets: 19 x -04:00, 1 x +00:00
# PIDs in file order: 20481 ... 20515 20655 20519 ... 20546
```

**The six questions Claude asked me,** verbatim in substance. They were pointed at the claims it thought were
weakest, which is why the journal says I may not have found the fingerprint claim without them.

1. Joe's point 3: every failure says `invalid user`. Could any of the 19 have succeeded with the right password?
2. Joe's point 4: the last line is another failure, and the alert ran until 03:20. What can you say about what happened after the last line?
3. "a full OpenSSH SHA256 fingerprint is 43" characters, so the one in the log "appears cut off". Does anything in the 20 lines tell you that?
4. The PID-ordering rule. Is that a fair use of outside knowledge, or a claim you wouldn't accept?
5. "The attacker" and "the attack". Does the log ever say that?
6. "Was the host compromised?" against "Does this auth.log excerpt show that web01 was compromised?" Is that the same question?

**Division of labor on the table:**
- Claude listed the claims, quoted the evidence lines, and ran the counts.
- The types and verdicts on the contested rows (C10, C17, C19, C24, C26 to C28, and the reframed question) are my answers, as written above.
- The uncontested rows are counts confirmed by the commands above.

**Amendment.** Instruction 1 was replaced, and instructions 6, 7 and 8 were added. Each has a cost line. The change
note at the bottom of `process.md` gives the reason for each, in my words.

**A correction during drafting.** Claude first wrote a "Not added" line in the change note, in my voice. It said
I could not write the `invalid user` point as a general instruction. I had never said that. Claude flagged
the problem itself and replaced the line with neutral wording before asking me. I then decided to make it
instruction 8.

## Act 4: `finding.md`, the tracking, and the handover

- **`finding.md`:** Claude drafted it only from conclusions already in `critique.md`, with no mention of the tool.
  I approved it unchanged.
- **Tracking:** created on 23 Sep 2026 at about 9:35 pm, after I approved it with "approved".

| Issue | Title | Assignee | Milestone | State |
|---|---|---|---|---|
| #6 | M02 Act 1: interview and review process | cjbatista | Milestone_01 | closed, done |
| #7 | M02 Act 2: fresh-context analysis of auth.log | cjbatista | Milestone_01 | closed, done |
| #8 | M02 Act 3: critique and process amendment | cjbatista | Milestone_01 | closed, done |
| #9 | M02 Act 4: finding for Priya and handover PR | cjbatista | Milestone_01 | open, closes when the PR merges (`Closes #9` in its description) |

  **How they were made, honestly.** The lab says to create these "through the connector, by asking, rather than
  by clicking around the GitHub interface". I asked Claude Code to create them. It did so through the GitHub web
  interface in the Claude app's built-in browser:
  - It opened a pre-filled new-issue URL (title, body, `assignees=cjbatista`, `milestone=Milestone_01`).
  - It read the form's sidebar to confirm the assignee and milestone before each click on Create.
  - It closed #6 to #8 with the Close issue button.

  The claude.ai GitHub integration could not be used because it only attaches files and cannot write anything
  (module 1, `integration-validation.md`). So this was the platform acting on my request, not the connector.

  **Reading against writing,** the distinction the lab points to. For this step it was the same browser session
  both ways. That session lost its GitHub sign-in partway through, and I signed back in myself.

- **Milestone and board:** I used Joe's existing `Milestone_01` rather than creating `Milestone 1`. There is no board.
  Joe's note of 18 Sep 2026 in the module 3 lab says "Nobody is marked down for a board or for a milestone made by
  hand, in this module or in module 2".
