Mode: chat

# Act 1: the plan

Written Wed 21 Oct 2026, about 6:00 pm, after issues #39 to #42 and before anything in the repository changed. The
mode is `chat`: the work is directed from a Claude Code session on my Mac, not from a Project. `sessions/` has
the record.

## The repository, read as a stranger

I listed every branch's files before writing this (`sessions/file-lists-before.txt`). What a stranger starting at
`main` finds:

* A `README.md` that is one line: my name and the course. It points nowhere.
* Six loose files at the root with names that mean something only to me: `hello-world.md`, `help.me`,
  `help-response.md`, `instructor-response.md`, `integration-validation.md`, `usage-window.md`. Two are module 1
  graded work, two are the instructor's replies, two are the help channel. Nothing says which is which.
* `module_01/` and `module_02/` with real work. `module_03/` through `module_09/` each holding one stub line,
  "Module N work", and nothing else.
* `journal/` with entries 01 and 02. No 03, no 04, 05 or 06.
* `status/`, two files written by a bot this evening, unexplained.
* `feedback/unit-1.md`, the instructor's.

What the stranger does not find from `main`: module 3, which is complete on branch `module_03` with an open pull
request (#24); Project 1, complete on `project_01` (#34); the module 3 journal and the module 3 survey, both on
`module_03`; modules 4 and 5 in progress on their own branches. Most of the graded work in this repository is on
branches a stranger would have to guess at, and the only pointer to any of it is the pull request list.

I expected to find the work scattered. I did not expect that the single most useful fact for a reader, "this
module is on branch X, submitted as PR Y", was written down nowhere.

## What will change, in order

1. **`README.md` on `main` becomes the map.** One table: every module and project, the path to its work, the
   branch it lives on, the pull request it was submitted in, and its state (merged, open, in progress, not
   started). Under it, where each journal entry and survey is, with the missing ones listed as missing. Under
   that, one line for each file at the root and for `status/`. First, because every other change points at it
   and a reader has nowhere else to start.
2. **The seven stub `module_NN/README.md` files point at the real work.** Each one gets one more line: where this
   module's work actually is, by branch and pull request, or "not started" with the due date. Second, because a
   reader who lands in `module_03/` on `main` by browsing, rather than by reading the README, currently finds a
   stub that looks like the module was never done.
3. **Nothing else.** No moves, no renames, no new directories, no deletions.

## What each change is for

The reader is Joe, or anyone grading this, who has been finding my work every week because finding it was their
problem. After change 1 they open `README.md` and know where every piece is and what state it is in, without
opening a branch list. After change 2 a wrong turn into a stub directory still tells them where to go. The
second reader is me in six weeks, who will have forgotten which branch holds module 5.

## What I am deliberately not touching, and why

| Not touching | Why |
|---|---|
| `module_01/`, `module_02/`, `journal/module-01.md`, `journal/module-02.md` | Graded. Lookups find them where they are |
| `hello-world.md`, `integration-validation.md`, `usage-window.md` | Module 1 graded work at the root. Mapped, not moved |
| `help.me`, `help-response.md`, `instructor-response.md` | The help channel and the instructor's replies. The course says a response "comes back in your repository"; moving them might break that |
| Anything on `module_02`, `module_03`, `project_01`, `module_04`, `module_05` | Graded, submitted, or in progress on their own branches. This module's branch does not reach into theirs |
| `status/` | Written by `status.yml` every morning. A hand edit would be overwritten or would collide with the bot's push |
| `.github/workflows/status.yml` | Module 5 act 2 depends on it running unchanged |
| `course/`, `feedback/` | The instructor's files |
| The stub READMEs' existing line | Change 2 adds a line; it does not replace the one that is there |

## How act 4 can catch this out

Change 2 may turn out to be noise: seven near-identical lines nobody reads. Change 1 may be wrong in a different
way: a map on `main` goes stale the moment a branch merges, and nothing here keeps it current. If either turns
out so, that is what act 4 is for.
