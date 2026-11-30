# Act 3: interventions

The platform did the repository work; I directed it. The worker was a fresh Claude agent given `plan.md` and
`criteria.md`, told to make changes 1 and 2 and nothing else, and told not to commit. Its full report is in
`sessions/worker-report.md`; the checks are in `sessions/map-checks.md`. Every place I stepped in:

| # | What it did | What I did | Why |
|---|---|---|---|
| 1 | Described `help-response.md` as "the instructor's automated reply" | Corrected it to "the instructor's reply" | Nothing in the file says it was automated. `instructor-response.md` does say so, and that one kept the word. A map should not claim more than the thing it maps |
| 2 | Wrote "Module 1 was pushed straight to `main` with no pull request" | Corrected it: four of five commits went direct, the last arrived with PR #10 | I checked `git log --first-parent` and the ancestry of each module 1 commit. The sentence was mostly right and the part that was wrong is the part a grader would use |
| 3 | Reported that it could not record its fact checks because it was told not to create files, and listed the commands instead | Redirected the record into `sessions/map-checks.md`, written by me from its list | Criterion 6 needs the check recorded somewhere. Letting the worker create files would have widened what it could touch; writing the record myself kept the blast radius and still met the criterion |
| 4 | Put "none" in Project 2's branch cell and pointed its path cell at the assignment file | Accepted, unsure | Criterion 2 says no cell may be empty and only names "none" for the pull request cell. There is no branch to name, and inventing one would be worse. I let it stand and I am noting that criterion 2 did not anticipate a row for work that does not exist yet |
| 5 | Gave module 1 the state "merged" although it never had a pull request | Accepted, unsure | The fixed list in criterion 2 has no state for "on main without a PR". "merged" is what a reader needs to know (it is on `main`), and the sentence under the table explains. The doubt is that the word claims a process that did not happen for four of five commits |
| 6 | Stamped the PR check as 5:57 pm and warned the states would go stale by commit time | Reran `gh pr list` immediately before committing and replaced the stamp with that time | Criterion 7 is "at the time of the commit". Its warning was right and I acted on it rather than leaving a stale claim in |
| 7 | Added "Was due" to module 3's stub and "Due" to modules 4 to 6 | Accepted | The distinction is true: module 3 is submitted, the others are not. I had not asked for it and it is better than what I asked for |
| 8 | Did not open any branch's work directory to confirm the plan's word "complete" | Accepted | The map states branch and PR, which it checked. "Complete" is my claim in `plan.md`, not the map's, and it would have cost a read of every branch for a word the README does not use |
| 9 | Proposed nothing that moved a graded file | Nothing to reject | I checked anyway: the file lists of every branch before and after match, apart from one file I added myself on `module_05` |

**Rejections: none were needed.** The worker proposed no move, no rename and no deletion. The nearest thing to a
rejection is row 3, where I did not let it create the file it wanted to create.

**The one I nearly did not make** is row 2. The sentence read as true and I almost let it through on that basis.
What made me check was criterion 6: if every row has to be checked by command, so does the sentence under the
table. It took two commands and the sentence was wrong.

**On my own process.** Partway through act 3, while the worker was still reading, I switched the clone to
`module_05` to commit a working record and switched back. The files the worker edits are identical on both
branches, so git would have carried its edits along, but if it had been mid-write the commit could have picked
them up. I checked afterwards: the `module_05` commit holds one file, and the worker had not written yet. It
should not have been possible for me to make that mistake, and the fix is a second clone for module 5, not luck.
