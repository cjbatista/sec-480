Dashboard: https://claude.ai/artifact/GYtRX972b9DiMwQ8ivRAVV
Tickets in: 8    Tickets out: 8    Awkward ticket: SD-5873

Same dashboard on GitHub, no login needed: [module_08/dashboard/README.md](dashboard/README.md)

Checked against findings.json (run 2, b71566a): count_in 8, count_out 8, the same 8 IDs, two causes
(7 tickets on `\\fs07\hr\shared`, SD-5873 on `\\fs10\finance\projects`). Both versions draw only
dashboard/counts.json and dashboard/tickets.json, built from the committed files by dashboard_data.py;
dashboard_md.py writes the GitHub copy from those same two files.
