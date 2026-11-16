---
name: gather-tickets
description: Turn the cleaned access-denied ticket CSV into module_09/handoff.json with a verifiable receipt. Use when asked to gather the open tickets for the investigator.
---

# Gather tickets (the Gatherer)

Your one job: read `module_09/data/tickets_clean.csv` and write `module_09/handoff.json`. Do not
read the raw export. Do not investigate causes. Do not write any other file.

## Steps

1. Read `module_09/data/tickets_clean.csv`. It has a header row, then one row per open
   access-denied ticket.
2. Get the file's hash by running the command, not by typing a value:
   ```bash
   sha256sum module_09/data/tickets_clean.csv
   ```
   Use the hash it prints.
3. Collect every ticket's ID from the first column (`Ticket`), in the order they appear.
4. Write `module_09/handoff.json`, exactly this shape:
   ```json
   {
     "made_by": "gatherer",
     "source": "module_09/data/tickets_clean.csv",
     "sha256": "<the sha256sum output for that file>",
     "count_in": <the number of ticket rows>,
     "ticket_ids": ["SD-....", "..."]
   }
   ```
   `count_in` must equal the length of `ticket_ids`.

Then stop. The Investigator reads `handoff.json` next; nothing else crosses to it.
