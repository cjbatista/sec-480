# Memory test, fresh session: first answer, unedited

Session: brand-new Claude Code session (Claude desktop app, Code tab) opened on `~/SEC-480-Advanced-Topics`, branch `module_08`, at commit `b40d816`, 16 Nov 2026. The session was started from another Claude Code session because the `claude` CLI login had expired. Its first message was the question below, with this note added in front of it by the app:

> Background (from the session that started this one):
> Brand-new session opened on this repository for a memory test. Nothing has been said to you before this question. Answer from what you find; do not edit or create any file.
>
> Task:
> What are this crew's rules, and why?

Everything below the line is its first answer, exactly as it came back.

---

The crew's seven rules are in the root `CLAUDE.md`. Each one ends with a `why:` that points to a step in `module_07/crew-plan.md`. One thing to know first: most of those pointers don't match what the plan says. Details are at the end.

**The rules and their stated reasons:**

1. **Clean `tickets_export.csv` only with `module_08/clean.py`**, never by hand or by an agent. Why: preparing the data is code's job, so it runs the same way every time and anyone can read how.
2. **The Gatherer reads only `data/tickets_clean.csv`**, never the raw export. Why: the agent must not redo the cleaning a different way.
3. **The Gatherer writes exactly one file, `module_08/handoff.json`, with a receipt.** The receipt holds the source, the `sha256`, `count_in` and the ticket IDs. Why: the Gatherer-to-Investigator handoff is the one the author trusts least, so its state lives in one file that can be checked.
4. **The Investigator reads only `handoff.json` and `tickets_clean.csv`.** Why: the handoff stays honest only if one file carries it.
5. **The Investigator copies the receipt word for word into `findings.json`**, and adds `count_out` and the same IDs. Why: every claim can then be checked against the handoff.
6. **`module_08/readback.py` runs on every stop.** `.claude/settings.json` wires it to the Stop hook. It fails if:
   - the hash moved,
   - the receipt in `findings.json` doesn't match the handoff,
   - `count_in` and `count_out` differ,
   - or the ID sets differ.

   It passes when the crew hasn't run yet. Why: a ticket can be dropped at that handoff without any error, so the receipt lets the author check the result instead of trusting the report.
7. **A person approves `findings.md` before it reaches Whitlock.** Why: approval stays a person's job.

The idea behind all of them: code does the preparation, one file carries the state from one agent to the next, a script checks that file mechanically, and a person signs off at the end.

**Where the reasons don't hold up:**
- **The plan isn't on this branch.** `module_07/crew-plan.md` doesn't exist on `module_08`. It's only on the `module_07` branch (commit `8001739`).
- **The step numbers point at the wrong things.** That plan is about the SD-4889 audit-log investigation:
  1. build a timeline
  2. match the 4670 event to CHG-9659
  3. rule out the avscan red herring
  4. a person approves
  5. draft the reply

  Only rule 7 (step 4, a person approves) lines up. "Step 1, cleaning is code's job," "step 3, one file carries the handoff" and "the 1→2 handoff is trusted least" aren't in the plan. The plan says the handoff it trusts least is step 4→5.
- **Some reasons come from the lab instead.** The wording for rules 2 and 4 closely follows the example rules in `course/module_08/M08_lab_one-handoff.md`, lines 242–243. The lab's CP5 check wants rules that name a step in your own plan, "with no rule that only makes sense for someone else's crew."

The rules themselves are sound. What doesn't hold up is where their reasons point. I didn't run `readback.py`, and `handoff.json` and `findings.json` don't exist yet.
