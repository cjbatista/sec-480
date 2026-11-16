# Access-denied tickets: findings for Whitlock

**Status: DRAFT, waiting on a person's approval.** The crew changes no permissions and closes no tickets.

Source file: module_09/data/tickets_clean.csv, sha256 50077f83581efbe76e87320377d3445702df6c033898435405e01ef2efea77d7. Tickets in: 8. Tickets reported: 8.

## Overall

The tickets do not all share one cause. There are two causes: one covering the seven tickets on \\fs09\operations\shared, and a separate one for the single ticket on \\fs10\marketing\projects.

## Cause 1: Write access denied on \\fs09\operations\shared (7 tickets)

All seven tickets are on the same share and report the same kind of symptom: saving, writing or creating files is refused with access denied. Two of them state that opening or reading files still works. Because both the share and the symptom match, they share a cause.

- SD-5836 (\\fs09\operations\shared): Reading works but writes fail. The requester notes a Friday deadline.
- SD-5952 (\\fs09\operations\shared): Saving a copy fails with access denied. The requester mentioned trying a temporary password and was still denied. The password was removed from the ticket before review and is not reproduced here.
- SD-5475 (\\fs09\operations\shared): Saving fails with access denied. The requester says this has been happening since Wednesday.
- SD-5970 (\\fs09\operations\shared): Cannot save to the shared drive, access denied.
- SD-5823 (\\fs09\operations\shared): Files open fine but every save is refused.
- SD-5867 (\\fs09\operations\shared): Access denied when saving the quarterly file.
- SD-5422 (\\fs09\operations\shared): Cannot create new files on the shared drive.

## Cause 2: Access denied on \\fs10\marketing\projects, recurring after an earlier fix (1 ticket)

- SD-5119 (\\fs10\marketing\projects): Access denied on the marketing projects share. The requester says it was fixed Monday and is broken again, and the ticket status is Reopened. It is on a different share from the other seven, so it is treated as its own cause and is not grouped with them. The summary does not say whether the denial affects reading, writing or both.

## Notes

- These findings are based only on each ticket's share, category and summary. The tickets do not say what changed on either share, and no guess is made here.
- Every ticket in the handoff is reported once, in the handoff's order in findings.json. None were dropped, merged or added.
