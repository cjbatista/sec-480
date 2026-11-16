# Open access-denied tickets

Same data as the dashboard artifact linked in `../dashboard.md`, drawn by GitHub so it opens without
a claude.ai login. Built by `dashboard_md.py` from `counts.json` and `tickets.json`.

**8 open access-denied tickets went in and 8 findings came out, across 2 different shares and causes.**

| My count, by hand | Tickets in (count_in) | Tickets out (count_out) | Awkward ticket |
|---|---|---|---|
| 8 | 8 | 8 | SD-5873 |

- Same ticket IDs in my count, the receipt and the findings: **yes**
- Receipt hash matches `tickets_clean.csv`: **yes** (`40770f898c8cb74ceacf9f59a329314d34202e9d24a3dc24bde985f85a79b311`)
- Awkward ticket: **SD-5873**. It is open, but its status is not the word "Open", so a filter on Status = Open loses it.

## Tickets by share and cause

```mermaid
pie showData title Tickets by share and cause
    "Write/save denied on fs07/hr/shared" : 7
    "Access denied on fs10/finance/projects (reopened)" : 1
```

| Share | Cause | Tickets | IDs |
|---|---|---|---|
| `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | 7 | SD-5131, SD-5157, SD-5542, SD-5338, SD-5213, SD-5497, SD-5992 |
| `\\fs10\finance\projects` | Access denied on \\\\fs10\\finance\\projects (reopened) | 1 | SD-5873 |

## Every ticket

| Ticket | Share | Cause | Status | Finding |
|---|---|---|---|---|
| SD-5131 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Cannot save to the share; access denied on write. |
| SD-5157 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Files open (read works) but every save is refused. |
| SD-5542 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Cannot create new files on the share; a write is denied. |
| SD-5338 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Write fails while read works; requester has a Friday deadline. |
| SD-5213 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Access denied when saving the quarterly file. |
| **SD-5873** (awkward) | `\\fs10\finance\projects` | Access denied on \\\\fs10\\finance\\projects (reopened) | Reopened | Reopened: the summary says it was fixed Monday and is broken again, access denied on the finance projects share. Different share from the rest, so a separate cause. |
| SD-5497 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Access denied writing to the team folder on X:, which the ticket records as \\\\fs07\\hr\\shared. |
| SD-5992 | `\\fs07\hr\shared` | Write/save denied on \\\\fs07\\hr\\shared | Open | Save fails with access denied; the summary says since Wednesday. |
