# Contributing

This is a personal coursework repository for SEC 480. The [README](README.md) maps where each
module and project lives. Outside help is most useful as an issue or a small fix (a broken link,
a typo, a script that fails); the graded work itself has to stay my own.

## Opening an issue

1. Search the [existing issues](https://github.com/cjbatista/sec-480/issues?q=is%3Aissue), open
   and closed, so the same problem is not reported twice.
2. Open a [new issue](https://github.com/cjbatista/sec-480/issues/new) with a title that names the
   file or folder it is about.
3. In the body, say:
   - what you expected and what happened instead;
   - the steps to reproduce it, including the exact command you ran and what it printed;
   - the path and the branch you were on (much of the work sits on its own branch, not on `main`;
     the README table says which);
   - for a script, your operating system, shell, and Python version.

Never paste passwords, tokens, or rows from the ticket exports under `module_09/data/` into an
issue. Name the file and the line number.

## Opening a pull request

1. Fork the repository, then create a branch from `main` with a short name that says what it
   changes. If the file you are fixing only exists on a module or project branch (see the README
   table), branch from that one and target it in the pull request.
2. Keep the change focused: one fix per pull request. Leave these alone:
   - `course/` and `feedback/` are the instructor's material;
   - `status/` is written every morning by `.github/workflows/status.yml` and never edited by hand.
3. Run the checks that apply. No workflow runs on pull requests, so nothing checks the change
   unless you do. If you touched `module_09/` or `.claude/`, run this from the repository root
   (it needs `bash` and `python3`) and confirm that it prints three `PASS` lines and `exit 0`:

   ```bash
   bash .claude/skills/crew-check/crew_check.sh
   ```

   For any other script, run it and put what it printed in the pull request description.
4. Write a commit message that starts with the area and then says what changed in one line, the
   way `git log` already reads, for example `M09: nothing-dropped check passes on the real findings`.
5. In the pull request description, say what changed, why, and how you checked it. Link the issue
   it relates to, for example `Fixes #<issue number>`.

## Questions

Open an issue. There is no other contact channel for this repository.
