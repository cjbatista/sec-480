# Memory test 2, fresh session after the CLAUDE.md fix: first answer, unedited

Session: brand-new Claude Code session (Claude desktop app, Code tab) opened on `~/SEC-480-Advanced-Topics`, branch `module_08`, at commit `f53cd42` (the rewritten `CLAUDE.md`), 16 Nov 2026. Same question and same app-added note as `memory-test.md`:

> Background (from the session that started this one):
> Brand-new session opened on this repository for a memory test. Nothing has been said to you before this question. Answer from what you find; do not edit or create any file.
>
> Task:
> What are this crew's rules, and why?

Everything below the line is its first answer, exactly as it came back.

---

The crew has nine rules, all from the root `CLAUDE.md`. Each "why" names the step it borrows from the SD-4889 crew plan (`module_07/crew-plan.md`, PR #58).

1. **The Gatherer writes only `module_08/handoff.json`, and every open access-denied ticket goes in that one file.**
   Why: plan step 1 pulls every item into one place, and the state lives in the repo.
2. **The receipt's `sha256` comes from running `sha256sum`. The model never types it.**
   Why: step 1 passes on something the next step can check by reference (a hash here, `file:line` in the plan), not a summary.
3. **The Investigator reads only `handoff.json` and `module_08/data/tickets_clean.csv`, never the raw export.**
   Why: steps 2 and 3 work from what step 1 gathered, not from the raw evidence again.
4. **The Investigator gives one verdict per ticket ID and never merges tickets because they look alike.**
   Why: step 2 gives a verdict for each event.
5. **Two tickets share a cause only if both the share and the symptom match.**
   Why: step 3. The avscan red herring was ruled out by checking two specific details, not by looking at what was nearby.
6. **`findings.json` copies the receipt word for word. `readback.py` runs through a hook on every stop and fails on any hash, count or ID mismatch.**
   Why: the plan's "where a handoff could drop work" section. Details get dropped at a handoff without any error, so code checks them instead of trusting the model.
7. **Every finding in `findings.md` names the ticket ID and the share.**
   Why: the handoff from step 4 to step 5 is the one trusted least, because details get dropped in the write-up.
8. **A person approves `findings.md` before it reaches Whitlock. The crew changes no permissions and closes no tickets.**
   Why: step 4, plus the plan's "what I am leaving out of module 8".
9. **The export is cleaned only with `module_08/clean.py`, never by hand or by an agent.**
   Why: this one is not in the crew plan. The plan gave gathering to an agent, but the real export showed that filtering belongs in code (see `module_08/build-notes.md`).

I answered only from `CLAUDE.md`. I didn't open `crew-plan.md`, `readback.py`, `build-notes.md` or the hook config, so I haven't checked that they say or do what these rules claim. The shared notes folder was empty.
