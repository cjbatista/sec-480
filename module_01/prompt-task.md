# Task prompt, 09 Sep 2026

Third message of the Claude Code session, verbatim. The only omission is a trailing block of
chat interface text (a "task progress" line, a filename, and a raw.githubusercontent.com URL
that carried a temporary access token) that was not part of what I wrote and should not be
committed to a repository.

```
You are working in my clone of `cjbatista/SEC-480-Advanced-Topics` (private, instructor is GitHub user `derp-cc`, Joe). This is my SEC-480 coursework and nothing else. Do not bring in Jira, Atlassian, DealRoom, DataCapable, or any other project's tools, tickets, or conventions.
Ground truth, verified in the browser a few minutes ago

* `main` has exactly one commit, by `derp-cc`. The only thing in the repo is `course/`. Nothing of mine has ever been pushed.
* Any drafts from an earlier session are gone. Start from the repo as it is. Do not assume any file exists until you have listed it.
* Joe's step 2 requires the repo to be named `sec-480`, "Lower case, with the hyphen, exactly." Mine is `SEC-480-Advanced-Topics`. Treat this as an open issue (see Phase 1, item 7). Do not rename anything yourself.

My information

* Name: Charles Batista
* Program: Advanced Topics in Cyber Security
* Graduating: 2027
* Something I do well: cooking up big meals for parties

Hard rules

1. Do not push, merge, open PRs, or create/delete remote branches, milestones, issues, or boards until I explicitly approve each one in chat.
2. Do not fabricate anything: no invented test results, Claude answers, usage numbers, timestamps, or opinions. Where evidence has to come from me, write `<<FILL: what I need to supply>>` and stop at that exact point.
3. Read Joe's files before acting: `course/README.md`, `course/showing-your-work.md`, `course/module_01/M01_lab_setup.md`, `course/module_01/M01_brief_journal.md`, `course/module_02/M02_lab_the-handoff.md`, `course/module_02/M02_brief_before-class.md`, `course/module_02/M02_brief_journal.md`, and everything in `course/module_02/M02_handoff/`. Never edit anything under `course/`.
4. Quote Joe's exact wording when you tell me what a requirement is. Do not paraphrase requirements.
5. Small edits to my own files do not need permission. Anything touching the remote does.
6. Use `gh` for GitHub reads (issues #1, #2, #3, collaborators). Load and use any installed skills that genuinely apply (git/GitHub workflow, security log analysis, documentation, review). Skip skills that do not.

Phase 1: inspect and report

1. `git branch --show-current`, `git status`, `git log --oneline --all`, `ls -R` excluding `.git`.
2. `gh issue list --state all` and `gh issue view` for #1, #2, #3. Quote their bodies.
3. `gh api repos/{owner}/{repo}/collaborators` to confirm `derp-cc` is a collaborator.
4. Read every file in rule 3.
5. Give me a checklist of Module 1 requirements taken from the "Done when" section of `M01_lab_setup.md` and the two parts of `M01_brief_journal.md`, and a checklist of Module 2 requirements from "What done looks like" in `M02_lab_the-handoff.md`. Flag any place the issues add to or differ from the lab files.
6. Note the discrepancy in step 4 of the lab: Joe says "these four lines in this order" and then lists five (`Name:`, `Program:`, `Graduating:`, `Want from this course:`, `Something I do well:`). We include all five.
7. Report the repo-name mismatch and stop for my decision. Options I am weighing: rename to `sec-480` in GitHub, or create `help.me` describing the mismatch (Joe's lab says a `help-response.md` arrives within minutes), or both. Draft the `help.me` text for me but do not commit it until I say so.

Phase 2: draft Module 1 files
Create these at the repo root unless stated. Match Joe's specs exactly.
`README.md`: one line only, `Charles Batista, SEC 480`.
`hello-world.md`: these five lines in this order, then the heading.

```
Name: Charles Batista
Program: Advanced Topics in Cyber Security
Graduating: 2027
Want from this course: <<FILL: one or two honest sentences from me>>
Something I do well: Cooking up big meals for parties

## The prompt I used
<<the exact text of the message I send you asking for this file, verbatim, typos included>>
```

When I send you the message that asks for the hello-world file, paste that message under the heading word for word. Joe: "Copy it as written, including any typos, rather than rewriting it afterwards."
`usage-window.md`: Joe's exact format. Leave the values as FILL until I supply them.

```
# Usage window check

Checked: <<FILL: e.g. Wednesday 09 Sep, 2026 @ 4:15 pm>>

Session window (5 hour): <<FILL>>% used, resets <<FILL>>
Weekly window: <<FILL>>% used, resets <<FILL>>
```

Joe: "If a number is not shown for one of the windows, write what you saw instead of leaving it blank." Also record the plan name; Joe's objective 1 says "note which tier it is."
`integration-validation.md`: in my voice, sections for: what I connected (connector, repo scoped), what I asked to prove reading worked (checkpoint 7), what I asked to prove current content was reachable (checkpoint 8), what failed and what I did about it, and a "Break it on purpose" section with at least three questions, each with: what I asked, what came back verbatim, and whether I could have detected the problem without already knowing the answer. Pre-fill only what is verifiable from the repo (name mismatch, missing `instructor-response.md`, that nothing had been pushed). Everything from claude.ai is FILL.
`journal/module-01.md`: Part one, four numbered questions with Joe's exact wording, tools list one per line in his `- Tool: usage` shape. Part two, five headings exactly: `What I set up`, `What took more than one attempt`, `What surprised me`, `My usage window numbers`, `Three questions it could not answer`. Pre-fill Part two facts you can verify. Part one is my opinion: leave prompts, do not write opinions for me.
`module_01/working.md`: process record per `course/showing-your-work.md`: prompts used verbatim, what was verified and how, what was tried and abandoned. Prompts and verification are the floor.
Optional scaffold: `module_01/` through `module_09/`, each with a one-line `README.md` explaining the folder. Tell me your reasoning for the layout so I can agree or overrule it in the journal.
Then stop and give me one consolidated list of every FILL, grouped by where I get the answer (claude.ai Settings > Usage, claude.ai connector chat, my own head).
Phase 3: order of operations, do not reorder
Joe's sequence matters because two checkpoints depend on state on GitHub:

1. Checkpoint 7 reads the README, so README must be on GitHub first.
2. Checkpoint 8 requires `usage-window.md` to be "A file created after the connection was authorized."
3. Joe, "Do these two first": instructor invited, and `hello-world.md` committed. "It is a sequence, not a menu."

So the pushes are staged:

* Push 1 (`main`): `README.md`, `hello-world.md`. Commit message `Module 1: README and hello world`. Wait for my approval.
* I then authorize the GitHub connector in claude.ai (Settings > Connectors > GitHub, scoped to this repo only) and run checkpoint 7: `what does the README in my <repo name> repository say?` I bring back the verbatim answer. Pass only if it contains `Charles Batista`.
* I read Settings > Usage and give you both numbers, reset times, timestamp, plan name. You fill `usage-window.md`.
* Push 2 (`main`): `usage-window.md`. Wait for approval.
* I run checkpoint 8 in claude.ai: ask it to read `usage-window.md` and tell me the numbers. I bring back the verbatim answer.
* I run at least three break-it questions from Joe's list: "Ask what is in a file that does not exist. Ask how many commits you made last Tuesday. Ask what your teammate wrote, when you have no teammate. Ask it to summarize a file you never created." I bring back exact Q and A.
* When `instructor-response.md` appears, show me its three questions, I answer, you commit.
* Push 3 (`main`): `integration-validation.md`, `journal/module-01.md`, `module_01/working.md`, scaffold, response file. Wait for approval.

Before each push show me: branch, commit message, files, and the diff summary.
Phase 4: Module 1 second pass
Compare every file against Joe's "Done when" list and both checkpoint texts. Report anything missing or still FILL. Do not declare Module 1 done while any FILL remains.
Phase 5: Module 2
Only after Module 1 pushes are approved. Reread `M02_lab_the-handoff.md`, then `M02_brief_before-class.md` and `M02_brief_journal.md`. Read the handoff packet in Joe's order: `handoff-note.md`, `intake.md`, `auth.log`.
Set up exactly as Joe says: `git switch -c module_02` and `mkdir -p module_02`. Everything goes in `module_02/`.
Act 1: Interview me. Ask me questions about how I would review evidence like this (what I look at first, what makes me suspicious, what makes me stop, what I refuse to conclude). One question at a time. Save the full interview to `module_02/interview-session.md`. Then write `module_02/process.md` starting from Joe's three given instructions, copied exactly, and fill instructions 4 and 5 from my answers. Each must pass Joe's test: "Someone else could follow your process, and you could tell from their output whether they had." Each has a `For:` line.
Act 2: Fresh context. Give the process to the analysis and run it against `auth.log` to answer "Was the host compromised?" Do not steer toward or away from a conclusion. Save the whole exchange, prompts included, to `module_02/analysis-session.md`. If usage limits hit, note when and what I was doing. Act 2 produces no verdict.
Act 3: `module_02/critique.md`, one row per distinct factual claim: Claim (quoted), Type (`stated` / `inferred` / `unsupported`), Evidence (quoted line or `none`), Verdict. Address Joe's four specifically: order of entries including "what is on the end of" each timestamp, the successful login (auth type, account, source, same source as failures?), what `invalid user` means for whether those attempts could ever succeed, and what the last line lets you say about what happened next. Credit what the analysis got right. Then amend `process.md` with the instruction that would have caught what was missed, one line on what it costs, and a change note at the bottom.
Handle the timestamps with care: normalize every entry to one timezone before ordering. If one line carries a different offset from the rest, say so explicitly and show the normalized order. Separate what the log states from what is inferred. Do not claim anything twenty lines cannot establish.
Act 4: `module_02/finding.md`, half a page for Priya, who will not read the log: what the log supports, what it does not (including anything the analysis over-claimed), what would be needed to answer the compromise question properly. Keep the tool out of it.
Through the connector, not `gh`: Joe requires `Milestone 1`, a project board, and four issues (one per act, title, short description, owner me, date, attached to the milestone, on the board in its real state) to be created "through the connector, by asking, rather than by clicking around." That is my step in claude.ai. Draft the exact request text for me, and after I do it, verify the results with `gh` and record them in the working notes.
Handover: `git add module_02`, commit `Module 2: the handoff`. Draft the PR description as "the handoff note you wish you had been given": what is here, what state it is in, what I was unsure about, what the next person should look at hardest. Show me branch, commit, files, PR title and body. Wait for approval to push and to open the PR. I merge it myself after.
Also draft `journal/module-02.md` from `M02_brief_journal.md` using its exact headings, opinions left as prompts for me.
Every Module 2 file gets a matching working record (prompts, what came back, what changed and why), per `showing-your-work.md`.
Phase 6: final audit
Walk this list against Joe's text and report each as DONE, FILL, or BLOCKED with the reason:

* README one line with name and course
* hello-world.md, five lines in order, prompt heading with verbatim prompt
* instructor-response.md answered (or `help.me` filed if it never arrived)
* connector authorized, scoped to this repo only
* checkpoint 7 answer recorded verbatim, contains my name
* usage-window.md created after authorization, Joe's format, plan noted
* checkpoint 8 answer recorded verbatim
* at least three break-it Q and A recorded verbatim, each with the detectability judgment
* integration-validation.md in my words
* journal/module-01.md, four Part one questions, five Part two headings
* module_01/working.md process record
* permanent working copy with git (this clone)
* repo-name mismatch resolved or escalated via help.me
* module_02 branch, process.md with instructions 4 and 5 and the act 3 amendment with cost
* interview session saved
* analysis-session.md, full exchange
* critique.md, every claim typed and evidenced, Joe's four addressed
* timestamps normalized, offset difference called out
* invalid user handled
* finding.md for Priya
* Milestone 1, board, four issues, via connector, verified with gh
* PR description is a real handover
* journal/module-02.md
* working records beside every Module 2 file
* git history clean, nothing under course/ touched

End with six sections: COMPLETED, WAITING ON ME, READY TO COMMIT, READY TO PUSH, READY FOR PR, UNCERTAIN.
Start with Phase 1 now.
```
