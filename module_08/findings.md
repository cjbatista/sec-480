# Access-denied tickets: findings for Whitlock

**Status: checked against `tickets_clean.csv` and approved by me on 16 Nov 2026.** The crew changes no permissions and closes no tickets.

Source: module_08/data/tickets_clean.csv (sha256 40770f898c8cb74ceacf9f59a329314d34202e9d24a3dc24bde985f85a79b311). Tickets in: 8. Tickets reported: 8.

**There is more than one cause: two separate causes across the 8 tickets.**

## Cause 1: Write/save denied on \\fs07\hr\shared (7 tickets)

All seven tickets are on the same share, \\fs07\hr\shared. All seven report the same problem: writing or saving to the share is denied. Where a ticket mentions reading, reading works. Because the share and the problem both match, these seven tickets share one cause. The tickets do not say what changed on the share.

- SD-5131 (\\fs07\hr\shared): cannot save to the shared drive, access denied.
- SD-5157 (\\fs07\hr\shared): files open fine, but every save is refused.
- SD-5542 (\\fs07\hr\shared): cannot create new files on the shared drive.
- SD-5338 (\\fs07\hr\shared): writing fails and reading works. The requester has a Friday deadline.
- SD-5213 (\\fs07\hr\shared): access denied when saving the quarterly file.
- SD-5497 (\\fs07\hr\shared): access denied writing to the team folder on X:. The ticket records the share as \\fs07\hr\shared.
- SD-5992 (\\fs07\hr\shared): saving fails with access denied. The summary says this started Wednesday. The ticket was opened Monday 9 Nov, so that is probably Wednesday 4 Nov.

## Cause 2: Access denied on \\fs10\finance\projects (reopened) (1 ticket)

- SD-5873 (\\fs10\finance\projects): reopened. The summary says it was fixed Monday and is now broken again, with access denied on the finance projects share. It is on a different share from the other seven, so it is a separate cause and is not grouped with them.

## What to fix first

1. `\\fs07\hr\shared`. Seven people can open files but can't save, and SD-5338 has a Friday deadline. Check write/modify permission for the HR group on that share, and any permission or group change from about Wednesday 4 Nov on.
2. `\\fs10\finance\projects`. Find out what Monday's fix for SD-5873 was and what undid it.

## What changed from the crew's version

Claude Code did this check and these edits at my request.

- Took off the DRAFT label and added the status line above. I approved it after the check.
- Added the date note on SD-5992 (opened Monday 9 Nov, so "since Wednesday" is probably 4 Nov).
- Added "What to fix first" so Whitlock knows where to start.
- Checked every ticket line against `tickets_clean.csv`. The two causes and the grouping were right, and no closed or off-topic ticket is listed, so the findings themselves were left alone.
