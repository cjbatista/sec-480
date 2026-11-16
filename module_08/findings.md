# Access-denied tickets: findings (DRAFT)

**Draft. A person must approve this before it reaches Whitlock.** The crew changes no permissions and closes no tickets.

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
- SD-5992 (\\fs07\hr\shared): saving fails with access denied. The summary says this started Wednesday.

## Cause 2: Access denied on \\fs10\finance\projects (reopened) (1 ticket)

- SD-5873 (\\fs10\finance\projects): reopened. The summary says it was fixed Monday and is now broken again, with access denied on the finance projects share. It is on a different share from the other seven, so it is a separate cause and is not grouped with them.
