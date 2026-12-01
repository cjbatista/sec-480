# Access-denied tickets: Investigator findings

Receipt sha256: 50077f83581efbe76e87320377d3445702df6c033898435405e01ef2efea77d7 (count_in 8)

## Cause 1: write permission denied on fs09 operations shared folder (7 tickets)

All seven tickets are on \\fs09\operations\shared and show the same symptom: reads work but saves, copies, or new-file creation are refused with access denied. Both the share and the symptom match, so they share one likely cause.

- SD-5836 (\\fs09\operations\shared): writes fail, reads work. Requester has a Friday deadline.
- SD-5952 (\\fs09\operations\shared): save-a-copy is denied. The requester says a temporary password given to them by someone still gets denied. That password appears in the ticket text and should be reviewed by a person. It is not repeated here.
- SD-5475 (\\fs09\operations\shared): save fails with access denied since Wednesday.
- SD-5970 (\\fs09\operations\shared): cannot save, access denied.
- SD-5823 (\\fs09\operations\shared): files open, but every save is refused.
- SD-5867 (\\fs09\operations\shared): access denied when saving the quarterly file.
- SD-5422 (\\fs09\operations\shared): cannot create new files. Creating files is a write operation, so it falls under the same cause.

## Cause 2: recurring access denied on fs10 marketing projects share after earlier fix (1 ticket)

- SD-5119 (\\fs10\marketing\projects): the ticket was reopened. A fix on Monday worked briefly, then access denied returned. The share is different and the symptom recurred after a fix, so this is its own cause and is not the fs09 operations cause. Check what the Monday change did and whether it was reverted.

Status: these are likely causes from ticket text only. They are not confirmed. A person must approve this file before it goes to Whitlock. No permissions were changed and no tickets were closed.

Verdict: the tickets share more than one cause. Seven tickets share one cause (fs09 operations shared write denial). SD-5119 has a separate cause.
