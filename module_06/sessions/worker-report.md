# Act 3: the worker's report, verbatim

A fresh general-purpose agent (`claude-fable-5-1`) started from Claude Code with the brief below, working in the clone on branch `module_06`. Extracted from its transcript by script.

## The brief it was given

`````text
You are doing repository work under direction. Work in the git clone at /Users/charlesbatista/SEC-480-Advanced-Topics, which is checked out on branch `module_06`. Do not switch branches, do not commit, do not push, do not create or delete files, and do not run any command that changes the repository other than editing the files named below. Read-only git and gh commands are fine and expected.

First read these two files fully: module_06/plan.md and module_06/criteria.md. They are the specification. Then do change 1 and change 2 from the plan, in that order, exactly as written there:

Change 1: rewrite README.md at the repository root into the map the plan describes, meeting criteria 1, 2, 3, 4, 7 and 9. To fill the map, check the repository by command rather than from memory: `git ls-tree -r --name-only origin/<branch>` for each branch (main, module_02, module_03, project_01, module_04, module_05, module_06), `git branch -r`, and `gh pr list --repo cjbatista/sec-480 --state all --json number,title,headRefName,state`. Module 1 work is at the root and in module_01/ on main. Module 2 is in module_02/ on main (merged via PR #10). Module 3 is on branch module_03 (PR #24 open). Project 1 is on branch project_01 (PR #34 open). Modules 4, 5 and 6 are in progress on branches module_04, module_05, module_06 with no PRs yet. Project 2 is not started. Journals: journal/module-01.md and module-02.md on main, journal/module-03.md on branch module_03; 04, 05 and 06 do not exist and must be listed as missing. Surveys: surveys/module-03.md on branch module_03; S02 does not exist yet. Explain every root file in one line each, and status/ (written every morning by .github/workflows/status.yml, never edited by hand). The README must state the date and time (Eastern) at which the PR states were checked. Keep it under 80 lines.

Change 2: in each of module_03/README.md through module_09/README.md on this branch, keep the existing line exactly as it is and add exactly one more line saying where that module's work actually is (branch and PR number) or that it is not started, with the due date from the matching course/module_NN file if one exists. Modules 7, 8 and 9 have no course material yet; say "not started" for those.

Change nothing else. When done, reply with: the list of files you changed, the full new README.md text, the added line for each stub, and every command you ran to check a fact in the map. If anything in the plan or criteria seemed wrong or impossible to meet, say so plainly instead of working around it.
`````

## Its report

`````markdown
## Files changed (working tree only, nothing committed, nothing created or deleted, branch still `module_06`)

- /Users/charlesbatista/SEC-480-Advanced-Topics/README.md (rewritten, 53 lines)
- /Users/charlesbatista/SEC-480-Advanced-Topics/module_03/README.md through module_09/README.md (seven files, each +1 line, original line untouched; `git diff --stat` shows 1 insertion and 0 deletions per stub)

## Full new README.md

```
# Charles Batista, SEC 480

Map of this repository. Most graded work lives on its own branch, not on `main`; this table says
where. Pull request states checked against GitHub on **Wed 21 Oct 2026 at 5:57 pm Eastern**
(`gh pr list --repo cjbatista/sec-480 --state all`).

## Where the work is

| Work | Path | Branch | Pull request | State |
|---|---|---|---|---|
| Module 1 | [`module_01/`](module_01/) plus `hello-world.md`, `integration-validation.md`, `usage-window.md` at the root | `main` | none | merged |
| Module 2 | [`module_02/`](module_02/) | `main` | [#10](https://github.com/cjbatista/sec-480/pull/10) | merged |
| Module 3 | [`module_03/`](https://github.com/cjbatista/sec-480/tree/module_03/module_03) | [`module_03`](https://github.com/cjbatista/sec-480/tree/module_03) | [#24](https://github.com/cjbatista/sec-480/pull/24) | open |
| Project 1 | [`project-01/`](https://github.com/cjbatista/sec-480/tree/project_01/project-01) | [`project_01`](https://github.com/cjbatista/sec-480/tree/project_01) | [#34](https://github.com/cjbatista/sec-480/pull/34) | open |
| Module 4 | [`module_04/`](https://github.com/cjbatista/sec-480/tree/module_04/module_04) | [`module_04`](https://github.com/cjbatista/sec-480/tree/module_04) | none | in progress |
| Module 5 | [`module_05/`](https://github.com/cjbatista/sec-480/tree/module_05/module_05) | [`module_05`](https://github.com/cjbatista/sec-480/tree/module_05) | none | in progress |
| Module 6 | [`module_06/`](https://github.com/cjbatista/sec-480/tree/module_06/module_06) | [`module_06`](https://github.com/cjbatista/sec-480/tree/module_06) | none | in progress |
| Project 2 | none yet; assignment is [`course/module_06/M06_project.md`](course/module_06/M06_project.md) | none | none | not started |

States: merged (on `main`), open (PR awaiting review), in progress (branch exists, no PR), not started.
Module 1 was pushed straight to `main` with no pull request. On `main`, `module_03/` to `module_09/`
hold a one-line stub each that points to the row above.

## Journals and surveys

| Entry | Path | Branch |
|---|---|---|
| Journal, module 1 | [`journal/module-01.md`](journal/module-01.md) | `main` |
| Journal, module 2 | [`journal/module-02.md`](journal/module-02.md) | `main` |
| Journal, module 3 | [`journal/module-03.md`](https://github.com/cjbatista/sec-480/blob/module_03/journal/module-03.md) | `module_03` |
| Journal, module 4 | `journal/module-04.md` | **missing** |
| Journal, module 5 | `journal/module-05.md` | **missing** |
| Journal, module 6 | `journal/module-06.md` | **missing** |
| Survey, module 3 | [`surveys/module-03.md`](https://github.com/cjbatista/sec-480/blob/module_03/surveys/module-03.md) | `module_03` |
| Survey S02 (with Project 2) | `surveys/S02.md` | **missing** |

## What the files at the root are

| File | What it is |
|---|---|
| `README.md` | This map. |
| `hello-world.md` | Module 1 graded work: who I am and what I want from the course. |
| `integration-validation.md` | Module 1 graded work: proof the GitHub and connector integrations work. |
| `usage-window.md` | Module 1 graded work: the Claude plan and usage window check. |
| `help.me` | My note to the instructor through the help channel (repository name mismatch). |
| `help-response.md` | The instructor's automated reply to `help.me`. |
| `instructor-response.md` | The instructor's automated ACK of `hello-world.md`. |
| `course/` | The instructor's course material, one folder per module. Not edited by me. |
| `feedback/` | The instructor's graded feedback (`unit-1.md`). |
| `journal/` | Weekly journal entries, listed above. |
| `module_01/` to `module_09/` | One folder per module; see the map for which hold work on `main`. |
| `status/` | Written every morning by `.github/workflows/status.yml` (module 5): `issues.json` is every issue with its milestone, `taken-at.txt` the UTC time of the snapshot. Never edited by hand. |
| `.github/workflows/status.yml` | The GitHub Action that writes `status/`. |
```

## Line added to each stub (original first line kept byte for byte)

- module_03/README.md: `Done on branch `module_03`, submitted as pull request #24 (open). Was due Thursday 17 September, 9:00 pm.`
- module_04/README.md: `In progress on branch `module_04`, no pull request yet. Due Thursday 1 October, 9:00 pm.`
- module_05/README.md: `In progress on branch `module_05`, no pull request yet. Due Thursday 8 October, 9:00 pm Eastern.`
- module_06/README.md: `In progress on branch `module_06`, no pull request yet. Due Thursday 15 October, 9:00 pm.`
- module_07/README.md: `Not started. No course material for this module yet, so no due date.`
- module_08/README.md: same line as 07
- module_09/README.md: same line as 07

## Commands run to check facts (all read-only, run in /Users/charlesbatista/SEC-480-Advanced-Topics)

- `git status --short --branch` (confirmed on module_06, clean before edits)
- `git fetch --all --quiet`
- `git branch -r` (main, module_02, module_03, module_04, module_05, module_06, project_01; no project_02)
- `git ls-tree -r --name-only origin/<b>` for b in main, module_02, module_03, project_01, module_04, module_05, module_06
- `gh pr list --repo cjbatista/sec-480 --state all --json number,title,headRefName,state` -> #34 project_01 OPEN, #24 module_03 OPEN, #10 module_02 MERGED
- `TZ=America/New_York date '+%a %d %b %Y %H:%M %Z'` -> Wed 21 Oct 2026 17:57 EDT (the time written into the README)
- `cat README.md`; `cat module_0{3..9}/README.md`; `od -c module_0N/README.md` (confirmed each stub is exactly one line ending in \n)
- `git show origin/main:module_03/README.md` (stub identical on main)
- `head -5` on hello-world.md, help.me, help-response.md, instructor-response.md, integration-validation.md, usage-window.md, status/taken-at.txt; `head -c 300 status/issues.json`; `head -3 feedback/unit-1.md`
- `cat .github/workflows/status.yml`
- `grep -rniE 'due|deadline' course/module_0{3,4,5,6}/*.md course/README.md` (due dates for the stub lines)
- `grep -rhoE 'journal/[A-Za-z0-9_.-]+' course/ | sort -u` and the same for `surveys/` (what the course asks for: journal/module-01..06.md, surveys/module-03.md, surveys/S02.md)
- `sed -n 15,20p course/module_06/M06_survey.md` (S02 filename and due date)
- `git diff --stat origin/main origin/module_06` (before edits: only plan.md, criteria.md, sessions/file-lists-before.txt differ)
- After edits: `wc -l README.md` (53), `git status --short`, `git diff --stat` (8 files, 60 insertions, 1 deletion; the deletion is the old one-line README)

## Things in the plan or criteria that did not match the repository, or needed a judgment call

1. Plan says the stubs hold one line "Module N work". The actual line is longer: "Module N work. Course material for this module lives in `course/module_0N/` and is not edited here." Still one line; kept verbatim.
2. Project 1's directory is `project-01/` (hyphen), not `project_01/`. The map uses the real path.
3. Criterion 2 says no cell may be empty and only the PR cell may say "none". Project 2 has no work, so its path cell points at the assignment (`course/module_06/M06_project.md`) and its branch cell says "none". Module 1 has no PR; its state says "merged" because the work is on main, with a sentence under the table explaining that. A strict reader of criterion 2 might object to "none" in a branch cell; the honest alternative is an invented path, which I did not do.
4. Criterion 7 wants the PR states to match GitHub "at the time of the commit that wrote it". The README records the check time (5:57 pm Eastern, 21 Oct 2026). If you commit much later, rerun `gh pr list` and update that timestamp.
5. Criterion 6 wants the check recorded in `interventions.md` or `sessions/`. I was told not to create files, so that record is not written; the command list above is what should go there.
6. The due-date clause in change 2: I added the course due date on modules 3 to 6 (course file exists) and wrote "no due date" on 7 to 9 (no course material). Module 3's reads "Was due" since it is submitted.
7. `course/` journal brief for module 6 asks for `journal/module-06.md`; the plan's "no 03, no 04, 05 or 06" is right except 03 does exist on branch module_03, which the plan also says. Missing entries listed: journals 04, 05, 06 and surveys/S02.md.

Skipped: I did not open the branch work directories to verify the modules are "complete" as the plan claims; the map states branch and PR state only, which is what was checked. Risk: the README's PR states and timestamp go stale at commit time if that is later than 5:57 pm Eastern today.
`````
