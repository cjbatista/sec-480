# Finding for A. Whitlock: SD-4889, Marketing cannot save to X:\ on fs04

Cause: CHG-9659, a permission change made by jortega-admin at 13:32 that dropped MARKETING-RW from Modify to Read on \\fs04\marketing\shared (audit.log:5).
Not the cause: the avscan-ronin antivirus scan at 13:21 (audit.log:2). It was event 4663, READ_DATA only, it ran before the change, and it never altered a permission.

## What happened

At 13:32 Jo Ortega, under change ticket CHG-9659 ("permissions cleanup after audit finding"), changed the Marketing group's access on `\\fs04\marketing\shared` from Modify to Read and committed it at 13:33 (audit.log:5 and :6). That group is how the whole marketing team writes to the X: drive, so every save began failing at once. Reads still work because Read was left in place, which matches your 15:03 repro. The first denied save was Tess Ellison at 13:43, and Lena Brandt's was at 15:00 (audit.log:8 and :21).

## What to do now

Roll CHG-9659 back: restore MARKETING-RW to Modify on `\\fs04\marketing\shared` as an emergency change that references SD-4889 and CHG-9659. Jo Ortega should make or approve it, since it is their change. Verify by saving a test file from a marketing account before telling Lena it is fixed, because the filing deadline is tomorrow morning. The audit finding behind CHG-9659 is still open, so it should be redone later, scoped to what the finding actually required, tested with a marketing user, and announced to the team before it goes in.

## Three-line message for the ticket

> Found it: a permissions change this afternoon (CHG-9659, 13:32) set the Marketing share to read-only, which is why files open but saves are denied.
> We are rolling that change back now and will confirm with a test save from a marketing account before we close this.
> You should be able to save to X:\ again shortly. Sorry for the deadline-day scramble.
