# Act 3: how every fact in the map was checked

Criterion 6 asks that every row in the README map was checked against the repository by command, and that the
check is recorded. The worker could not write this file (it was told not to create files), so it reported its
commands and I wrote them down here, then ran my own checks on its output.

## Commands the worker ran, from its report

All read-only, in the clone, on branch `module_06`:

- `git status --short --branch`, clean before edits
- `git fetch --all --quiet`; `git branch -r`: main, module_02, module_03, module_04, module_05, module_06, project_01
- `git ls-tree -r --name-only origin/<b>` for each of those branches: the paths in the map
- `gh pr list --repo cjbatista/sec-480 --state all --json number,title,headRefName,state`: #34 project_01 OPEN, #24 module_03 OPEN, #10 module_02 MERGED
- `TZ=America/New_York date`: the check time written into the README
- `cat` and `od -c` on each stub README: each exactly one line ending in a newline, before the edit
- `git show origin/main:module_03/README.md`: the stub is identical on `main`
- `head` on each root file and on `status/`; `cat .github/workflows/status.yml`: the one-line descriptions
- `grep -rniE 'due|deadline' course/module_0{3,4,5,6}/*.md`: the due dates in the stub lines
- `grep -rhoE 'journal/[A-Za-z0-9_.-]+' course/` and the same for `surveys/`: what the course asks for, so the missing entries could be named
- `git diff --stat origin/main origin/module_06` before editing; `wc -l README.md`, `git status --short`, `git diff --stat` after

## Checks I ran on what came back

| Check | Command | Result |
|---|---|---|
| No graded file moved | `git ls-tree -r --name-only origin/<b>` for every branch, diffed against `sessions/file-lists-before.txt` | One line differs: `module_05/sessions/working.md`, which I added on `module_05` during act 3. Nothing moved, nothing removed |
| Only the planned files changed | `git diff --name-status origin/main` excluding `module_06/` | `README.md` and the seven stubs. Nothing else |
| Stubs kept their line | `git diff -U0 -- module_0*/README.md` | 7 insertions, 0 deletions |
| README length | `wc -l README.md` | 53 lines |
| "automated reply" for `help-response.md` | `grep -n automat help-response.md` | No match. Corrected to "reply" |
| "automatically" for `instructor-response.md` | read the file | Line 4: "this file came back to you automatically". Kept |
| "pushed straight to main with no pull request" for module 1 | `git log --first-parent origin/main` and `git merge-base --is-ancestor` for each module 1 commit | Four commits direct to `main` on 9 Sep; `c69db03` on 23 Sep came through `module_02` and PR #10. Corrected |
| Descriptions of `hello-world.md` and `usage-window.md` | read both | Match the files |
| PR states at commit time | `gh pr list --state all` rerun just before the commit; the README's timestamp replaced with that time | #34 open, #24 open, #10 merged, unchanged |
