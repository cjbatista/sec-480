# Charles Batista, SEC 480

Map of this repository. Most graded work lives on its own branch, not on `main`; this table says
where. Pull request states checked against GitHub on **Wed 21 Oct 2026 at 6:12 PM Eastern**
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
| Module 6 | [`module_06/`](https://github.com/cjbatista/sec-480/tree/module_06/module_06) | [`module_06`](https://github.com/cjbatista/sec-480/tree/module_06) | [#47](https://github.com/cjbatista/sec-480/pull/47) | open |
| Project 2 | none yet; assignment is [`course/module_06/M06_project.md`](course/module_06/M06_project.md) | none | none | not started |

States: merged (on `main`), open (PR awaiting review), in progress (branch exists, no PR), not started.
Module 1 has no pull request of its own: four of its five commits went straight to `main` on 9 Sep, and the last one (`c69db03`, 23 Sep) arrived with PR #10. On `main`, `module_03/` to `module_09/`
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
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to open an issue or a pull request here. |
| `hello-world.md` | Module 1 graded work: who I am and what I want from the course. |
| `integration-validation.md` | Module 1 graded work: proof the GitHub and connector integrations work. |
| `usage-window.md` | Module 1 graded work: the Claude plan and usage window check. |
| `help.me` | My note to the instructor through the help channel (repository name mismatch). |
| `help-response.md` | The instructor's reply to `help.me`. |
| `instructor-response.md` | The instructor's automated ACK of `hello-world.md`. |
| `course/` | The instructor's course material, one folder per module. Not edited by me. |
| `feedback/` | The instructor's graded feedback (`unit-1.md`). |
| `journal/` | Weekly journal entries, listed above. |
| `module_01/` to `module_09/` | One folder per module; see the map for which hold work on `main`. |
| `status/` | Written every morning by `.github/workflows/status.yml` (module 5): `issues.json` is every issue with its milestone, `taken-at.txt` the UTC time of the snapshot. Never edited by hand. |
| `.github/workflows/status.yml` | The GitHub Action that writes `status/`. |
