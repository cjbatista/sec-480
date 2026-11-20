# Access-denied ticket findings

Receipt: made_by gatherer, source module_09/data/tickets_clean.csv, count_in 8, sha256 50077f83581efbe76e87320377d3445702df6c033898435405e01ef2efea77d7.

## Cause 1: write denied on fs09 operations shared (7 tickets)

All seven tickets are on \\fs09\operations\shared and describe the same symptom: saving, writing or creating files is refused with access denied, while the share can still be opened or read.

- SD-5836, share \\fs09\operations\shared: write fails, read works; deadline Friday.
- SD-5952, share \\fs09\operations\shared: saving a copy fails with access denied. The ticket says a temporary password was given and did not help. The password is already [REMOVED] in the ticket text and is not repeated here.
- SD-5475, share \\fs09\operations\shared: save fails with access denied since Wednesday.
- SD-5970, share \\fs09\operations\shared: cannot save; access denied.
- SD-5823, share \\fs09\operations\shared: files open, every save is refused.
- SD-5867, share \\fs09\operations\shared: access denied when saving the quarterly file.
- SD-5422, share \\fs09\operations\shared: cannot create new files. Creating files is a write operation, so it falls under this cause, but the ticket does not mention saves, so confirm it when checked.

## Cause 2: access denied on fs10 marketing projects after earlier fix (1 ticket)

- SD-5119, share \\fs10\marketing\projects: reopened. A fix on Monday worked briefly, then access denied returned. This is a different share and a recurring symptom, so it is its own cause and is not grouped with the fs09 tickets.

## Summary

The tickets share more than one cause: seven tickets share the fs09 operations shared write-denied cause, and SD-5119 has its own cause on fs10 marketing projects.
