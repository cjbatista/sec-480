# Charles Batista, SEC 480

Map of this repository. Modules 1 to 9 and Projects 1 to 3 are merged into `main`. The final
project is in progress on the `final` branch. Pull request states checked against GitHub on
**Thu 3 Dec 2026 at 2:20 PM Eastern** (`gh pr list --repo cjbatista/sec-480 --state all`).

## Where the work is

| Work | Path | Branch | Pull request | State |
|---|---|---|---|---|
| Module 1 | [`module_01/`](module_01/) plus `hello-world.md`, `integration-validation.md`, `usage-window.md` at the root | `main` | none | merged |
| Module 2 | [`module_02/`](module_02/) | `main` | [#10](https://github.com/cjbatista/sec-480/pull/10) | merged 24 Sep |
| Module 3 | [`module_03/`](module_03/) | `main` | [#24](https://github.com/cjbatista/sec-480/pull/24) | merged 3 Nov |
| Project 1 | [`project-01/`](project-01/) | `main` | [#34](https://github.com/cjbatista/sec-480/pull/34) | merged 3 Nov |
| Module 4 | [`module_04/`](module_04/) | `main` | [#51](https://github.com/cjbatista/sec-480/pull/51) | merged 30 Nov |
| Module 5 | [`module_05/`](module_05/) | `main` | [#52](https://github.com/cjbatista/sec-480/pull/52) | merged 30 Nov |
| Module 6 | [`module_06/`](module_06/) | `main` | [#47](https://github.com/cjbatista/sec-480/pull/47) | merged 30 Nov |
| Project 2 | [`project-02/`](project-02/) | `main` | [#50](https://github.com/cjbatista/sec-480/pull/50) | merged 30 Nov |
| Module 7 | [`module_07/`](module_07/) | `main` | [#58](https://github.com/cjbatista/sec-480/pull/58) | merged 30 Nov |
| Module 8 | [`module_08/`](module_08/) | `main` | [#65](https://github.com/cjbatista/sec-480/pull/65) | merged 30 Nov |
| Module 9 | [`module_09/`](module_09/) | `main` | [#70](https://github.com/cjbatista/sec-480/pull/70) | merged 1 Dec |
| Project 3 | [`project-03/`](project-03/) | `main` | [#75](https://github.com/cjbatista/sec-480/pull/75) | merged 1 Dec |
| Final project, Proving Ground | [`proving-ground/`](https://github.com/cjbatista/sec-480/tree/final/proving-ground) | [`final`](https://github.com/cjbatista/sec-480/tree/final) | [#90](https://github.com/cjbatista/sec-480/pull/90) into `final`, more to come | in progress, due 8 Dec |

States: merged (on `main`), in progress (work continues on its branch). Module 1 has no pull
request of its own: four of its five commits went straight to `main` on 9 Sep, and the last one
(`c69db03`, 23 Sep) arrived with PR #10. Final project pull requests go into `final`, not `main`,
as the assignment asks.

## Journals and surveys

| Entry | Path | State |
|---|---|---|
| Journal, module 1 | [`journal/module-01.md`](journal/module-01.md) | on `main` |
| Journal, module 2 | [`journal/module-02.md`](journal/module-02.md) | on `main` |
| Journal, module 3 | [`journal/module-03.md`](journal/module-03.md) | on `main` |
| Journal, module 4 | [`journal/module-04.md`](journal/module-04.md) | on `main` |
| Journal, module 5 | [`journal/module-05.md`](journal/module-05.md) | on `main` |
| Journal, module 6 | [`journal/module-06.md`](journal/module-06.md) | on `main` |
| Journal, module 7 | [`journal/module-07.md`](journal/module-07.md) | on `main` |
| Journal, module 8 | [`journal/module-08.md`](journal/module-08.md) | on `main` |
| Journal, module 9 | [`journal/module-09.md`](journal/module-09.md) | on `main`; heading 1 is still mine to write |
| Survey, module 3 | [`surveys/module-03.md`](surveys/module-03.md) | on `main` |
| Survey S02 (with Project 2) | [`surveys/S02.md`](surveys/S02.md) | on `main` |
| Survey S03 (with Project 3) | [`surveys/S03.md`](surveys/S03.md) | on `main` |

## What the files at the root are

| File | What it is |
|---|---|
| `README.md` | This map. |
| `CLAUDE.md` | Standing rules for the module 8 and 9 ticket crew. |
| `.claude/` | Skills, the investigator subagent and settings from modules 8 and 9 and Project 3. |
| `hello-world.md` | Module 1 graded work: who I am and what I want from the course. |
| `integration-validation.md` | Module 1 graded work: proof the GitHub and connector integrations work. |
| `usage-window.md` | Module 1 graded work: the Claude plan and usage window check. |
| `help.me` | My note to the instructor through the help channel (repository name mismatch). |
| `help-response.md` | The instructor's reply to `help.me`. |
| `instructor-response.md` | The instructor's automated ACK of `hello-world.md`. |
| `course/` | The instructor's course material, one folder per module, plus `final/`. Not edited by me. |
| `feedback/` | The instructor's graded feedback (`unit-1.md`, `unit-2.md`). |
| `journal/` | Weekly journal entries, listed above. |
| `surveys/` | The self-rating surveys, listed above. |
| `module_01/` to `module_09/` | One folder per module, all on `main`. |
| `project-01/` to `project-03/` | One folder per project, all on `main`. |
| `status/` | Written every morning by `.github/workflows/status.yml` (module 5): `issues.json` is every issue with its milestone, `taken-at.txt` the UTC time of the snapshot. Never edited by hand. |
| `.github/workflows/status.yml` | The GitHub Action that writes `status/`. |
