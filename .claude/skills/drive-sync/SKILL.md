---
name: drive-sync
description: Puts the crew's finished results (the demo page and the Checker's results) into a Google Drive folder through the Google Drive connector, so the owner can open them outside GitHub. Use when asked to send the results to Drive or to prove the Drive connector works for this project.
---

# Send the results to Google Drive

GitHub holds the code. This Skill puts a copy of the results where a shop owner would look, in
Google Drive, through the Google Drive connector.

## Steps

1. Check that `proving-ground/output/check-results.json` says `"result": "PASS"`. If not, stop
   and say so: only checked work goes to Drive.
2. Say which folder the files will go into and what they are, and wait for a yes before writing
   anything to Drive. Create the folder `Proving Ground results` if it does not exist.
3. Upload only these two files, with the Drive connector, and nothing else:
   - `proving-ground/output/page.html`
   - `proving-ground/output/check-results.json`
4. Read the folder back through the connector and report the file names and the link.
5. Ask the owner to take a screenshot of the files in Drive and save it in `proving-ground/proof/`.
   Do not take or save it yourself.

## What this never does

Upload `visitors.json`, `checkout.js`, the prompt or any other file. Share a file or folder with
anyone. Change a Drive setting. Delete anything in Drive.
