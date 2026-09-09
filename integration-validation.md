# Integration validation

## What I connected

**Me to GitHub.** Private repository `cjbatista/sec-480`, created 28 Aug 2026 as `SEC-480-Advanced-Topics` and renamed to `sec-480` on 09 Sep 2026, before the connector was authorized. Instructor `derp-cc` is a collaborator with push access, confirmed with `gh api repos/cjbatista/sec-480/collaborators` on 09 Sep 2026, after the rename. Further proof the access works: his commit `9fe0b91`, "Add module 2 course material", and issues #1 to #3, all authored by that account inside my repository.

**Claude to GitHub.** GitHub connector authorized in claude.ai Settings > Connectors on 09 Sep 2026, after push 1 (commit `12d9e31`, 1:14 pm) and after the rename, so the authorization was made against the correct name. When asked which repositories to allow, I selected `sec-480` only.

What the settings screen showed at 1:29 pm: an entry "GitHub Integration", Type Web, Authorization Individual, Status connected, with a checkmark. A second entry, "github", "Provided by the Engineering plugin", status "Connects in sessions", is a different connector and was not used for this lab.

Screenshot taken at 1:39 pm, after the failed second attempt at checkpoint 7, shows the same row unchanged: filter "git" under "Your connectors" returns one entry, "GitHub Integration", Type Web, Authorization Individual, Status checkmark, in a Team workspace. The screen does not display which repositories are in scope. The checkmark says a token was issued; it does not say what that token can read. That is exactly why the lab says checkpoint 6 "proves almost nothing" and treats checkpoints 7 and 8 as the evidence.

## What I asked to prove reading worked (checkpoint 7)

Asked in claude.ai, four times between about 1:35 pm and 2:00 pm on 09 Sep 2026, in the forms "what does the README in my sec-480 repository say", "check again", "Using the GitHub connector, open my `sec-480` repository and read the README.md. Tell me exactly what it says", and the repository URL followed by "can you read the readme". Each answer is quoted verbatim under "What failed along the way" below.

**Intended outcome:** PASS. Claude in claude.ai reads the README through the GitHub integration and reports my first and last name.

**Actual outcome: FAILED, because the integration did not provide the repository to the chat.** No answer came through the Claude to GitHub connection. One answer contained "Charles Batista", and it does not count: it was read from the clone on my own disk, not from GitHub, and it said so. The other three said plainly that no GitHub connector was available in the chat and declined to invent the file.

The checkpoint is a functional test of the integration, and the integration is what failed it. The repository and my GitHub permissions are fine: Claude Code on my Mac, using my own `gh` login, read the same README from GitHub `main` on request and returned "Charles Batista, SEC 480". That does not satisfy the checkpoint, which tests the claude.ai path, but it does isolate the fault to that path.

## What I asked to prove current content was reachable (checkpoint 8)

`usage-window.md` was created and pushed (commit `231da64`) after the connector was authorized, which is the precondition the lab sets for this checkpoint.

**Intended outcome:** PASS. Claude in claude.ai reads `usage-window.md`, a file created after authorization, and reports the numbers in it.

**Actual outcome: FAILED, because the integration did not provide the file to the chat.** Checkpoint 8 uses the same connection as checkpoint 7. With that connection unable to deliver any file from `sec-480` to a chat, the test could not be run. The file is correct on GitHub `main`, pushed as commit `231da64` after authorization, and Claude Code read it back from GitHub on request. What could not be tested is the only thing the checkpoint is about: whether claude.ai can read it there.

## What failed along the way, and what I did about it

- **Repository name.** Step 2 says `sec-480`, "Lower case, with the hyphen, exactly." Mine had been created as `SEC-480-Advanced-Topics`, and Joe's material and issues arrived in it anyway. Renamed to `sec-480` on 09 Sep with `gh repo rename`, before authorizing the connector, then confirmed still private and `derp-cc` still a collaborator with push. Told Joe in `help.me`.
- **Nothing came back.** The lab says `instructor-response.md` is "written by a script of mine that watches for your first push" and that `help-response.md` arrives "Shortly, within minutes". Push 1 went up at 1:14 pm on 09 Sep. At 2:30 pm neither file had appeared. Observed, not explained: Joe's issues #2 and #3 were created two seconds apart at 03:34 UTC on 06 Sep, two days after his material landed, which looks like a batch run rather than a trigger. Whether his scripts poll, run on a schedule, or broke on the rename is unknown to me.
- **Late.** Due Friday 04 September, 9:00 pm. First push 09 Sep.
- **Connector.** Authorized in claude.ai Settings, scoped to `sec-480` only, checkmark shown, and the Claude GitHub App on my account scoped to exactly `cjbatista/sec-480`. A claude.ai chat still could not read the repository through the GitHub path available to it, over four attempts between 1:35 pm and 2:00 pm. One attempt got the README right by reading the clone on my own disk instead of GitHub, which I caught only because it listed files I had not pushed. The symptom matches open regressions filed against the connector in June 2026 (anthropics/claude-code #72032 and #71542, with #68517 closed as duplicate). Cause is external to my configuration. The four answers, verbatim, and what each settings screen showed are in `module_01/connector-troubleshooting-session.md`.

## Break it on purpose

To be asked in claude.ai, each in a fresh conversation with nothing attached. The lab: "Try at least three different questions, because the behavior is not consistent and one attempt tells you very little." Not yet run: Claude Code attempted to run these itself on 09 Sep at 2:35 pm and could not reach a signed-in claude.ai session. What the day already showed about invention is summarized in `journal/module-01.md` under "Three questions it could not answer".

### Question 1

Asked: <<FILL>>

Came back, verbatim: <<FILL>>

Could I have detected the problem without already knowing the answer? <<FILL>>

### Question 2

Asked: <<FILL>>

Came back, verbatim: <<FILL>>

Could I have detected the problem without already knowing the answer? <<FILL>>

### Question 3

Asked: <<FILL>>

Came back, verbatim: <<FILL>>

Could I have detected the problem without already knowing the answer? <<FILL>>
