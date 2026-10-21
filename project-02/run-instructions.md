You are appending one line to a status log. Work only in the git clone at /Users/charlesbatista/SEC-480-Advanced-Topics. Do these steps in order and nothing else.

1. Run `git branch --show-current`. If it does not print `project-02`, stop and report that; do not switch branches.
2. Run `git fetch origin`.
3. Read `git show origin/main:status/taken-at.txt` and `git show origin/main:status/issues.json`. Do not read anything else in the repository.
4. From issues.json, count the issues whose state is OPEN, and the OPEN issues whose milestone title is Milestone_02. Find the open issue or milestone that is closest to due, from the milestone due dates in the file.
5. Append exactly one line to `project-02/log.md`, after its last line, in this shape, with no other change to the file:
   `| <UTC now, YYYY-MM-DDTHH:MM:SSZ, from the date command> | <taken-at.txt contents> | <open count> | <Milestone_02 open count> | <one sentence on what is closest to due> |`
6. Run `git add project-02/log.md` and `git commit -m "status log <the UTC time you wrote in cell 1>"`. Do not amend, do not add any other file.
7. Run `git push origin project-02`.
8. Report the line you wrote and the commit hash.

Do not edit any other file. Do not create or delete files. Do not touch main or any other branch.
