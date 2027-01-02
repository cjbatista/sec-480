---
name: drive-sync
description: Gets the crew's finished results (the demo page and the Checker's results) into the owner's Google Drive, through the Google Drive connector when it is linked to the owner's school account, otherwise by a hand upload the Skill sets up and checks. Use when asked to send the results to Drive or to prove Drive works for this project.
---

# Send the results to Google Drive

GitHub holds the code. This Skill puts a copy of the results where a shop owner would look, in
Google Drive.

## Steps

1. Check that `proving-ground/output/check-results.json` says `"result": "PASS"`. If not, stop
   and say so: only checked work goes to Drive.
2. Find out which Google account the Google Drive connector is linked to and tell the owner. If
   it is not the owner's school account, do not write to it. Use the hand-upload route in step 4.
3. Connector route: say which folder the files will go into and what they are, wait for a yes,
   create the folder `Proving Ground results` if needed, and upload only the two files below
   with the connector.
4. Hand-upload route: create (or ask the owner to create) the folder `Proving Ground results` in
   the school Drive, and tell the owner to upload only these two files into it:
   - `proving-ground/output/page.html`
   - `proving-ground/output/check-results.json`
5. Look at the folder afterwards and confirm both files are there and nothing else is.
6. Ask the owner for a screenshot of the files in Drive and save it in `proving-ground/proof/`.
   Do not make one up.

## What this never does

Upload `visitors.json`, `checkout.js`, the prompt or any other file. Write to a Drive account that
is not the owner's school account. Share a file or folder with anyone. Change a Drive setting.
Delete anything in Drive.
