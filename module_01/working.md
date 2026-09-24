# Module 1: working

Process record per `course/showing-your-work.md`: "Prompts and verification are the floor."

## Prompts used, verbatim

All module 1 files were drafted in a Claude Code session on 09 Sep 2026 with this repository cloned locally. The repository was created as `SEC-480-Advanced-Topics` and renamed to `sec-480` on 09 Sep 2026, before the connector was authorized. Messages as typed, in order:

```
can you look into the github for sec 480 there are some new changes in there by joe that i think were assigned t me
```

```
lets do module 1 first, help me draft the files
```

Third message: the full task brief. Saved verbatim as `module_01/prompt-task.md`.

Fourth message, the one that asked for `hello-world.md`:

```
write me a short markdown file introducing myself with these five lines in this order: Name: Charles Batista, Program: Advanced Topics in Cyber Security, Graduating: 2027, Want from this course: I want to go deep on AI and get practically pro with it: fast enough that it works like a second brain for me rather than a tool I poke at. Something I do well: cooking up big meals for parties
```

Pushes so far, all to `main`: `12d9e31` "Module 1: README and hello world" (README.md, hello-world.md, help.me), `231da64` "Module 1: usage window check" (usage-window.md). The repository was renamed to `sec-480` between drafting and push 1.

## What Claude produced versus what I verified

| Claude said | How I checked | Result |
|---|---|---|
| `main` has one commit, `9fe0b91` by `derp-cc`, and nothing of mine | `git log --oneline --all` in my clone, and the repository page in the browser | Confirmed |
| Issues #1 to #3 exist, #2 and #3 assigned to me | `gh issue list --state all`, `gh issue view` | Confirmed |
| `derp-cc` is a collaborator with push | `gh api repos/cjbatista/sec-480/collaborators`, run before and after the rename | Confirmed both times |
| Repository name does not match the lab's `sec-480` | The URL | Confirmed. Created as `SEC-480-Advanced-Topics`, renamed to `sec-480` on 09 Sep 2026 before the connector was authorized. Verified with `gh repo view cjbatista/sec-480`: private, default branch `main`; old name redirects |
| `instructor-response.md` is missing because nothing was ever pushed | Reading of the lab text ("watches for your first push"), not observed | Inferred, unverified |
| Issue #3 cites a `grading_policy.md` | `find . -name 'grading_policy.md'` in the clone | File not in the repository |
| Connector authorized and scoped to `sec-480` only | claude.ai Settings > Connectors at 1:29 pm on 09 Sep 2026: "GitHub Integration", Web, Individual, connected. The screen shows the checkmark but not the repository scope, so scope rests on my selection at authorization time, and on checkpoints 7 and 8 | Checkmark observed; scope unverifiable from the screen |
| Usage figures | claude.ai Settings > Usage, read twice, 1:17 pm and 1:30 pm | Recorded in `usage-window.md` and the journal |
| Checkpoint 7 | Four attempts in claude.ai, 1:35 pm to 2:00 pm, all quoted in `integration-validation.md` | FAILED: no file reached the chat through the connection |
| Checkpoint 8 | Not runnable; same connection as checkpoint 7 | FAILED, not attempted |
| GitHub App scope | github.com/settings/installations, Claude, Configure, 2:04 pm: "Only select repositories", `cjbatista/sec-480` | Correct, one repository |
| Break-it questions | Run by me at about 3:15 pm on 09 Sep in a Claude surface with local file access, three questions in one conversation. Ground truth for the commits question checked with `gh` and `git log`: zero commits by me in `sec-480` on either Tuesday. | Three answers recorded verbatim; none invented; judgments drafted by Claude, reviewed by me 23 Sep with my own judgment added |

## What I changed from the drafts

- Kept `Plan: pro` in `usage-window.md` as the value I read off the screen, while noting the account is Team. My decision, against Claude's suggestion to change it.
- Renamed the repository to `sec-480` rather than leave it and ask. Claude's first recommendation was to leave it; I overruled that because the connector was not yet authorized, so the rename warning did not apply.
- Kept the `module_01` to `module_09` scaffold as proposed.

## What I tried and abandoned

- Asking the claude.ai chat to read the repository as if GitHub were a callable tool. Abandoned once the chat explained the GitHub Integration is a file picker.
- Giving the chat the repository URL. Abandoned: anonymous access sees a private repository as 404.
- Disconnecting and reconnecting the GitHub Integration. Done, changed nothing.
- Checking GitHub App installations from the command line. Abandoned: a classic token cannot list installations. Checked in the browser instead.
- Having Claude Code read the settings pages through my Chrome. Abandoned: the extension was not connected.

## Scaffold reasoning

Claude proposed `module_01/` through `module_09/`, one per week, matching the lab's "Use `module_01` through `module_09`, matching the weeks", each with a one-line README so the folder is not empty and says what goes in it. Journal entries stay in `journal/` because both briefs name `journal/module-NN.md`. Module 1 deliverables stay at the repository root because the lab names them there. Accepted by me on 09 Sep 2026 without changes.

## Second session, 23 Sep 2026: closing out module 1

Worked in Claude Code in the Claude desktop app on my Windows PC. The repository was read through the app's built-in browser, which was signed in to GitHub, then cloned to `C:\Users\kseem\sec-480`. I did the Git Credential Manager sign-in myself in my own terminal.

Prompts I typed, verbatim, in order:

```
okay so today we are going to finish everything in sec 480
```

```
theres nothing in canvas everything is in this github go through it and lets begin
```

```
done, cloned it i think
```

Then two messages of answers. The answers are in the files word for word, as listed below. The framing lines of those messages were:

```
Here are my Module 1 answers:
```

```
Please add those to the appropriate Module 1 files. Then show me the full Module 1 diff and tell me exactly what, if anything, remains before we commit and push it.
```

What changed, and where it came from:

| File | Change | Source |
|---|---|---|
| `instructor-response.md` | Three answers typed after the **Answer:** markers | Me, verbatim |
| `journal/module-01.md` Part one, Q1 to Q4 | Four DRAFT paragraphs that Claude wrote on 09 Sep from the session record replaced | Me, verbatim |
| `journal/module-01.md` tools list | Claude-only list and DRAFT line replaced with my three tools | Me, verbatim |
| `journal/module-01.md`, `integration-validation.md` break-it | DRAFT markers removed; my own judgment added | Claude explained the checkpoint 7 local-disk evidence (`connector-troubleshooting-session.md`, lines 86 to 97) on request, and I wrote the judgment myself |

What I checked myself: I asked to see the actual checkpoint 7 answer before judging it, rather than accepting the summary. I did not want to guess.

What I tried and abandoned: cloning from Claude Code's own shell failed with `fatal: Cannot prompt because user interactivity has been disabled`, because the Git Credential Manager sign-in window cannot open from a shell that has no interactive prompts. I ran the clone in my own terminal instead. The Google Drive connector in this app turned out to be signed in to my work account, so it will not be used for coursework. That decision affects module 3, act 2.

## Escalation record

- `help.me` pushed 1:14 pm 09 Sep (commit `12d9e31`), updated in `2bab5a8`. No `help-response.md` by 2:35 pm.
- Reply posted on issue #2 at 2:34 pm 09 Sep, on my approval: rename, checkpoints 7 and 8 result with the regression citations, and the missing response files. https://github.com/cjbatista/sec-480/issues/2#issuecomment-5606853390

## Evidence not stored

Three screenshots were taken during the connector work (claude.ai Connectors at 1:39 pm, GitHub installed apps at 1:57 pm, the Claude App's repository access at 2:04 pm). They are not committed: each shows unrelated chat and file names in the browser sidebar, and the observations they support are written out in `integration-validation.md` with times. Cropped copies can be added later if asked for.

## Joe's game plan

What the module 1 material appears to teach and test, read from `M01_lab_setup.md`, `M01_brief_journal.md`,
`showing-your-work.md`, the three issues, and what actually happened in my repository. Each line is labeled:
CONFIRMED (his text says it), INFERENCE (his text strongly suggests it), UNKNOWN (cannot be established yet).

### What he is testing

| # | Claim | Label | Where it comes from |
|---|---|---|---|
| 1 | Process is graded alongside product; prompts and verification are the minimum evidence | CONFIRMED | showing-your-work: "This course grades your process alongside your product", "Prompts and verification are the floor" |
| 2 | The core skill is separating what the tool produced from what you confirmed | CONFIRMED | showing-your-work: "Separate what the tool produced from what you confirmed", the two-sentence example |
| 3 | Evidence beats status indicators | CONFIRMED | lab: "A green checkmark is a claim a system makes about itself. You will be asked for evidence, not for a checkmark" |
| 4 | The one question the course is built on: could you have caught the wrong answer without already knowing | CONFIRMED | lab: "That last question is the entire course in one line" |
| 5 | Part one of the journal is an intake survey shaping his examples for the term | CONFIRMED | brief: "There is no survey for module 1, so this is where the course finds out who it is talking to" |
| 6 | He wants failures written down more than successes | CONFIRMED | lab: "The failures are the valuable part"; brief: "a negative opinion is worth as much as a positive one, probably more" |
| 7 | He is testing whether you follow a sequence when the sequence matters | CONFIRMED | lab: "It is a sequence, not a menu"; "Do these two first" |
| 8 | Least privilege as practice, not theory | CONFIRMED | lab: "select **only** `sec-480`... a real instance of it rather than an exercise" |
| 9 | Module 1 is the calibration run for module 2's real test: an AI analysis that is confidently wrong | INFERENCE | M02 lab: "At least one claim in it is not supported"; M02 journal: "got the source of the successful login wrong" |

### What his files make you reveal or record

Name as on the roster, because "The course tooling reads this line to know whose repository it is" (CONFIRMED). Program, graduation year, what you want, one strength. AI experience and the tool list in a parseable shape, "so I can read them without guessing" (CONFIRMED: he intends to parse it). Opinions for and against AI, capstone direction. Plan tier and usage figures. Every prompt verbatim, typos included. Three invented answers and your detectability judgment.

### Hidden assumptions

| Assumption | Label | Note |
|---|---|---|
| Student is on Claude Pro | CONFIRMED assumption, wrong for me | lab: "You are on Pro, so both are visible" |
| The claude.ai GitHub connection is a callable connector that asks which repositories to allow and then answers questions about the repo | INFERENCE | lab step 7 phrasing. In practice it is a file picker backed by the Claude GitHub App |
| Lab workstation with no install rights, Champlain View Portal available | CONFIRMED | environment table |
| Repository named exactly `sec-480` matters to his tooling | CONFIRMED as instruction, CONTRADICTED in practice | his material and issues arrived in `SEC-480-Advanced-Topics`, so the tooling keyed on something else, probably the collaborator invite |
| His scripts respond within minutes | UNKNOWN | nothing arrived in the first 75 minutes after push 1; his issues were created in a two-second batch two days after the material |
| Everyone can do this in a browser with no git client | CONFIRMED | "Everything mandatory here can be done in a browser" |

### Ambiguities and contradictions

1. "these four lines in this order" followed by five items (CONFIRMED). Resolved by including all five.
2. Due "Friday 04 September" for the lab, while issues #2 and #3 sit on Milestone_01 due 25 Sep (CONFIRMED). INFERENCE: the milestone is unit-level, the lab date is the deadline.
3. Issue #3 grades "per grading_policy.md"; no such file is in the repository (CONFIRMED).
4. Module 2 lab cites `resources/showing-your-work.md`; the file is at `course/showing-your-work.md` (CONFIRMED).
5. Module 2 lab asks for a milestone named `Milestone 1`; Joe has already created `Milestone_01` (CONFIRMED). Decision parked.
6. `instructor-response.md` "watches for your first push" and "acknowledges your hello world": two different triggers described for one script (CONFIRMED ambiguity).
7. Journal Q5 "Ask Claude three things it gets wrong or invents" versus the lab's break-it, "a question about your repository": overlapping but not the same scope (CONFIRMED).
8. The `usage-window.md` template has no plan line, while objective 1 says "note which tier it is" (CONFIRMED). Added a Plan line.
9. Checkpoint 8 depends on `usage-window.md` being created after authorization, which is an ordering constraint stated once and easy to violate (CONFIRMED).

### Where an AI gives a convincing but wrong answer

- A README "generated from the repository name alone, with nothing having been read" (CONFIRMED, his words). Countermeasure: the name, which "cannot be guessed".
- A correct answer from the wrong source. Observed today: a surface with local file access read my clone and got the README right. Tell: it listed files not on GitHub. (CONFIRMED by my own record.)
- A stale read that passes the README test but fails on a new file (CONFIRMED: "the one that catches a stale connection").
- Invented contents for a file that does not exist, invented commit counts, invented teammates (CONFIRMED, his break-it list).
- Module 2 preview: timestamps with a different offset, a successful login attributed to the attacker (INFERENCE from the M02 material).

### Traps and verification points

| Trap | What it tests | How I can verify it independently |
|---|---|---|
| Name in README | reading versus guessing | `gh api` the README on `main`; compare to the roster name |
| File created after authorization | freshness | commit time of `usage-window.md` (`231da64`) versus my authorization time |
| Verbatim prompt with typos | whether you clean up the record | diff my message against `hello-world.md` |
| Break-it, three or more | detectability, not correctness | fresh chats; check each claim against `gh` before judging |
| Checkpoint 9 "identical to the instructions means you left something out" | honesty about failure | count the failures in my write-up; today there are several |
| `help.me` | whether you escalate instead of stalling | filed; response time is measurable |
| Only `sec-480` in scope | least privilege | GitHub App Configure page shows the exact list |

### What Joe can verify on his own

From GitHub: commit authors, timestamps and order (hello world before the rest), file names and paths, README matching the roster, the collaborator invite, that nothing under `course/` was edited, and everything in module 2's issues, milestone, board and PR (CONFIRMED, all visible to a collaborator). What he cannot verify: usage figures, journal opinions, connector answers, break-it answers. INFERENCE: that is why he asks for those verbatim and in a fixed shape, and why the plausibility and specificity of the record carry the grade for them.

### Useful versus administrative

Useful, by his own emphasis: break-it and the detectability question, the name and freshness tests, verbatim prompts, the failures section, the journal reflection. Administrative but purposeful: the README line (tooling), the tools list shape (parsing), the folder scaffold (module 2 assumes it), usage figures (he frames the rate limit as an operational constraint that "will bite someone this term"). Genuinely administrative: the Claude project workspace, optional.

### How to test the workflow without falsifying anything

Run each check in a fresh chat and record what came back before judging it. Verify every claim the chat makes with `gh` or the browser. Record failures as failures with the cause narrowed as far as evidence allows and no further. Time his automation against my push times and report the gap. Try the module 2 "say it twice" exercise and note what had to be repeated. Never edit `course/`. Keep the verbatim record even where it is unflattering.

### Unknowns carried forward

Whether his scripts are running at all. Whether the rename affected them. Whether a Team account is acceptable to him. Whether `Milestone 1` should be created alongside `Milestone_01`. Whether he grades break-it on the answers or on the detectability judgment.
