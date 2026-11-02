You are appending one record to a status log. Work only in the git clone at /Users/charlesbatista/SEC-480-Advanced-Topics. Do these steps in order and nothing else. Read no file in the repository except the ones named here. Never guess, estimate, or use remembered data; every value comes from a command you ran in this session.

1. Run `git branch --show-current`. If it does not print `project-02`, stop. Report that and do nothing else. Do not modify the repository, do not switch branches.
2. Run `git rev-parse HEAD`. Record the output as the starting commit.
3. Run `date -u +%Y-%m-%dT%H:%M:%SZ`. Record the output as the run time.
4. Run `git fetch origin`. If it fails for any reason, go to step F with failed step `fetch origin` and the error text verbatim. Do not use any `origin/*` reference from before this fetch.
5. Run `git rev-parse origin/main`. Record the full hash as the source commit.
6. Run `git show <source commit>:status/taken-at.txt`. If the command fails, or prints nothing, or prints anything other than one timestamp in the form `YYYY-MM-DDTHH:MM:SSZ`, go to step F with failed step `read taken-at.txt` and the specific problem. Otherwise record it as the snapshot time.
7. Run `git show <source commit>:status/issues.json`. If the command fails, prints nothing, or the output does not parse as JSON, go to step F with failed step `read issues.json` and the specific problem.
8. Compute the age: run time minus snapshot time, in whole minutes, rounded down. Verdict: `FRESH` if the age is 15 or less, `STALE` if more than 15.
9. From the parsed issues.json: open count = records whose `state` is `OPEN`; Milestone_02 open count = open records whose milestone title is `Milestone_02`; closest to due = one sentence naming the open milestone or issue with the nearest due date in the file. If any of these cannot be computed because a required field is missing or invalid in any record, write `UNVERIFIABLE` in that cell and name the value and the reason in a few words in cell 9. Compute the others normally. If everything computed, cell 9 is `ok`.
10. Append exactly one line to `project-02/log.md`, after its last line, with no other change to the file, in this shape:
    `| <run time> | <source commit> | <snapshot time> | <age> | <FRESH or STALE> | <open count> | <Milestone_02 open count> | <closest-to-due sentence> | <ok, or UNVERIFIABLE list> |`
11. Run `git add project-02/log.md` and `git commit -m "status log <run time>"`. Do not amend. Do not add any other file.
12. Run `git push origin project-02`. If it fails, do not retry with force, do not amend, do not fetch and merge. Record the error.
13. Report: the line you wrote, the commit hash, and the push result (succeeded, or the error verbatim).

F. Failure record. Do not write a status row. Append to `project-02/failures.md`, after its last line, this record, filling every field from what you actually observed:

    ## <run time>
    * Branch and commit at start: project-02, <starting commit>
    * Failed step: <step name from above>
    * Reason: <the exact error or problem, verbatim where possible>
    * Could not verify: <every value not reached: snapshot time, open count, Milestone_02 open count, closest to due>
    * Repository changes before stopping: none
    * Committed locally before the push was attempted; if this record is on origin, the push succeeded. <If step 4 failed, add: The fetch failed, so the push is expected to fail for the same cause.>

    Then run `git add project-02/failures.md` and `git commit -m "status log failed <run time>"`. Then run `git push origin project-02`; if it fails, do not retry with force and do not amend. Report the record, the commit hash, and the push result verbatim. Do nothing else.

Do not edit any other file. Do not create or delete files. Do not touch `main` or any other branch. Do not change the headers or any existing line of `log.md` or `failures.md`.
