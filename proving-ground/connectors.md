# Connectors

## Google Drive

**What it does for this project.** It holds a copy of the crew's finished results where a shop
owner would look: the demo store page (`page.html`) and the Checker's results
(`check-results.json`), in a folder called `Proving Ground results` in my Champlain Google Drive.
Only those two files are in it. No visitor file, no code, no prompt.

**How it got there, honestly.** The Google Drive connector in my Claude Code session was linked to
my work Google account, not my Champlain one, and I did not want to put a school project into a
work Drive. So I did not use the connector for the upload. I signed in to my Champlain Drive in the
browser, created the folder, and uploaded the two files by hand. The `drive-sync` Skill
(`.claude/skills/drive-sync/SKILL.md`) has a connector route and a hand-upload route, and this was the
hand-upload route. I did not run the crew's output through the connector itself.

**Proof.** `proving-ground/proof/drive-proving-ground-results.png`: the folder in my Champlain Drive
showing `check-results.json` and `page.html`, with "2 uploads complete". The two files are the ones in
`proving-ground/output/` from the 4 December checkout run.

## GitHub

**What it does for this project.** It holds everything and tracks the work:

- The repository `cjbatista/sec-480`, with the work on the branch `final`.
- The plan: milestones #4 `Dec 4 Check-in` and #5 `Final Project Completion`, and issues #78 to #87,
  made by the `plan-keeper` Skill, tracked on the private board `SEC 480 Final Project`.
- Pull requests merged into `final`: #90, #93 and #94.
- The run: `proving-ground/run-prompt.md` tells a fresh Claude Code session to run the crew, write
  `proving-ground/status.md` and push it to `final`.
- The pull request from `final` into `main` that hands the project in.

**Proof.** The issues and milestones above, `proving-ground/pm/plan-log.md` (what the Skill did and
when), the pull requests listed above, and the commit that writes `proving-ground/status.md`.
