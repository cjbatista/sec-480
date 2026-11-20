Findings for Whitlock: open access-denied tickets (8)

The tickets have more than one cause: two causes in total.

Cause 1: Write access missing on \\fs09\operations\shared (read works). 7 tickets.
All seven are on the same share and have the same symptom: reading works, but saving or creating files is refused.
- SD-5836, \\fs09\operations\shared: Write fails, read works.
- SD-5952, \\fs09\operations\shared: Saving a copy fails with access denied. The ticket mentions a temporary password, which was removed in the clean file. The password is not the cause, because the denial happens on save.
- SD-5475, \\fs09\operations\shared: Save fails with access denied since Wednesday.
- SD-5970, \\fs09\operations\shared: Cannot save to the shared drive.
- SD-5823, \\fs09\operations\shared: Opens files fine, every save is refused.
- SD-5867, \\fs09\operations\shared: Access denied when saving the quarterly file.
- SD-5422, \\fs09\operations\shared: Cannot create new files. Creating a file is a write, so it fits the same symptom.

Cause 2: Recurring access denial on \\fs10\marketing\projects (an earlier fix did not hold). 1 ticket.
- SD-5119, \\fs10\marketing\projects: Reopened after a fix on Monday. It is on a different share, so it is its own cause and is not grouped with the others.

Shared cause: no. There are two causes. Seven tickets share one, and SD-5119 is separate.
