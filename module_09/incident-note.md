## What leaked

One temporary password was exposed in the Summary field of ticket SD-5952. The ticket belongs to Priya Okafor and relates to the shared folder `\\fs09\operations\shared`. The ticket was still open when it was found, but Whitlock had already reset the password, so it was no longer active. I have not included the password in this report.

## Where it went

In last week's lab scenario, the crew read the ticket and the Investigator copied the password into `findings.md`, which could be viewed by anyone with repository access.

This week's work identified the password in the original raw export, `module_09/data/tickets_export.csv`. That file was preserved unchanged as evidence. I also pasted a CSV excerpt into a ChatGPT conversation, so I cannot claim that the password was never exposed to an AI session. Claude's Cowork session did not open or print the raw export. The repository history check found the raw export was the only committed file containing a match for the temporary-password pattern.

## What I changed

I added a rule to `CLAUDE.md` requiring the crew not to open the raw export. I also added `scrub_passwords.py` to replace temporary passwords with `[REMOVED]` while preserving every row. It replaced one value and kept all 13 lines.

I changed `clean.py` so it reads from the scrubbed copy instead of the raw export, and updated its error messages so they do not expose row contents. I also updated the crew files and added two checks: one to detect remaining passwords and another to make sure no open tickets are missing.

The cleanup kept all eight open access-denied tickets, including SD-5952.

## How I know

I used the five recorded check outputs to verify the changes:

* The raw-export password check found the temporary-password pattern on line 5 and exited with code 1, as expected.
* The scrubbed-copy password check found no matches and exited with code 0.
* The crew-output password check found no matches and exited with code 0.
* The broken-copy test correctly detected that SD-5952 was missing, reported 7 of 8 found, and exited with code 1.
* The real findings test reported 8 of 8 found and exited with code 0.

The outputs as they ran, from `module_09/runs/`:

```
01_no_password_raw.txt
module_09/data/tickets_export.csv: line 5 matches the temporary-password pattern
exit 1

02_no_password_scrubbed.txt
no matches
exit 0

03_no_password_crew.txt
no matches
exit 0

04_nothing_dropped_broken.txt
missing: SD-5952
7 of 8 found
exit 1

05_nothing_dropped_real.txt
8 of 8 found
exit 0
```

The additional readback check also reported that eight records went in and eight came out, the IDs matched, the hash matched, and all eight tickets were named in `findings.md`.

## AI use

I used Claude through the Cowork desktop app on November 16, 2026. I found the checkpoint ticket and Summary column myself in GitHub. Claude entered that information into the GitHub web editor and committed it.

Claude wrote the password-scrubbing script, both test scripts, the changes to `clean.py`, and the rules added to `CLAUDE.md`. Claude also ran the checks and the crew workflow. The crew run happened inside Cowork because my Claude Code login on the Mac had expired.

Claude worked from the lab's description of the temporary-password pattern. I did not come up with that pattern description myself. The prompts and instructions used during the work are recorded in `module_09/sessions/working.md`. The ones that mattered most:

* "Do not open or inspect the raw export. Do not create the scrub script before the required checkpoint."
* "I found the checkpoint information myself in GitHub: Ticket: SD-5952. Column: Summary."

Claude also laid out the facts and check outputs for this note and committed it through the web editor from my draft.
