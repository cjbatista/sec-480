# Video

**Where it is:** `proving-ground/video.mp4` in this repository, on the `final` branch (21 MB, 8 minutes 52 seconds).

It is my own screen and my own voice. The file was cut down from a longer recording (11 minutes 58 seconds) so it fits the 6 to 10 minute limit, and compressed so it is small enough for GitHub. Claude Code did the cutting and compressing with ffmpeg. The cuts removed a first attempt at `/run-crew` that I ran in the wrong folder, a few stretches of silent waiting, and a chat about committing the plan log. Nothing was added, and nothing in the live runs was changed.

## When each part starts

| Part | What it shows | Starts at |
|---|---|---|
| 1 | My topic and who it is for | 0:00 |
| 2 | The crew running live, each role named | 1:02 |
| 3 | A check failing on the broken copy, then passing on the real output | 2:18 |
| 4 | The plan-keeper Skill making an issue, and the issue in GitHub | 3:54 |
| 5 | The scheduled run's commit in GitHub | 6:48 |
| 6 | One thing I would change, and why | 7:28 |

## Corrections to what I said

- **Part 4:** the issue the plan-keeper Skill made in the video is issue **#97**, for pull request **#95**. The other numbers I said there ("45" and "this issue 95") were slips.
- **Part 6:** the results page does have a "What was found" column for every rule. What it does not have is a recommendation for the shop owner when a rule fails. That is the one thing I would add.
- **Part 5:** I started the by-hand run at about 6:38 pm and the status file records it finishing at 6:41 pm. The first session was opened in the wrong folder, so the named subagents and Skills were not loaded for that run. This is explained in `skills.md`.
