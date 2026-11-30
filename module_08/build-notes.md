# Build notes: my crew plan against the crew I built

Claude Code wrote these notes from the run records and our session, at my request.

## 1. Where the build matched my crew plan

The shape held. One agent gathers everything into one file in the repo (step 1), the next gives a
verdict per ticket (step 2), and a person approves before anything goes out (step 4). The handoff I
said I trusted least in the plan, the one into the write-up, is exactly where run 1 broke.

## 2. Where it did not, and why

- **Step 1 split, and the filtering went to code.** The plan gave gathering to an agent. The real
  export had a Reopened ticket and quoted commas in the Summary, and an agent could filter those
  differently each run. So `clean.py` does the filtering and the Gatherer only writes the receipt.
  That's why the cleaning rule in `CLAUDE.md` says it isn't in my plan. I also had `clean.py`
  stop on a shifted header or a short row, because it was padding them silently.
- **The write-up moved.** The plan had the agent write the output. The app blocks subagents from
  writing report files, so in run 1 `findings.md` never got written. Now the Investigator returns the
  text and the session that called it saves it.
- **"One file between agents" leaked.** The Investigator stuck to `handoff.json` and the cleaned
  CSV in both runs. But the session running the crew read more: my `count.md` in both runs, and in
  run 2 it also read run 1's draft findings from the app's shared notes folder
  (`ai/run-1.md`, `ai/run-2.md`, full commands in the exported transcripts). The plan never said
  anything about what the orchestrating session can see.
- **The hook fires earlier than I expected.** The Stop hook runs whenever the main session stops,
  including once while the Investigator was still working (hook log 21:55:31Z and 21:59:55Z). Both
  times `readback.py` said "nothing to reconcile yet". The OK only came on the final stop.

## 3. One CLAUDE.md rule I would cut or change

The `readback.py` rule. It only checked counts, IDs and the hash, so run 1 passed with no
`findings.md`. I changed it to also fail if `findings.md` is missing or leaves out a ticket
(1f1d0dc). Next I'd add a rule that the crew never reads `count.md` or anything outside the repo:
in both runs the session read my count before gathering, and my count is supposed to be the check on
the crew, not something the crew can see.

## 4. The crew as built

```mermaid
flowchart LR
    S[(Whitlock's Google Sheet)] -->|File > Download > CSV| E[data/tickets_export.csv<br/>committed untouched]
    E -->|clean.py, code, same every run| C[data/tickets_clean.csv<br/>8 open access-denied]
    CM[CLAUDE.md<br/>standing rules] -.read at session start.-> M
    M[Main session] -->|loads| G[Gatherer<br/>Skill: gather-tickets]
    C --> G
    G -->|runs sha256sum| H{{handoff.json<br/>receipt: sha256, count_in, IDs}}
    H --> I[Investigator<br/>subagent: investigator]
    C --> I
    I -->|writes| F[findings.json<br/>receipt echoed, count_out]
    I -->|returns text| M
    M -->|saves word for word| FM[findings.md]
    ST[Stop hook<br/>.claude/settings.json] -->|runs| RB[readback.py]
    H -.-> RB
    F -.-> RB
    FM -.-> RB
    RB -->|appends OK or FAIL| L[readback-hook.log]
    FM --> P[Me: check and approve]
    F -->|dashboard_data.py| D[Dashboard artifact]
    P --> W[Whitlock: findings.md + dashboard link]
```

## AI use

Products: Claude Code in the Claude desktop app (Code tab), model Claude Opus 5.5. The dashboard is
a claude.ai artifact (the Data type), made from Claude Code with its Artifact tool rather than in a
claude.ai chat. Its numbers come only from `dashboard/counts.json` and `dashboard/tickets.json`,
which `dashboard_data.py` builds from `count.md`, `handoff.json`, `findings.json` and
`tickets_clean.csv`.

- Claude Code wrote `clean.py`, `readback.py`, the Gatherer Skill, the Investigator subagent, the
  Stop hook, `dashboard_data.py` and the drafts of `CLAUDE.md`. I read them; every rule in
  `clean.py` has a comment. I counted the tickets myself for `count.md`.
- Memory test: two brand-new Claude Code sessions on this repository, each asked "What are this
  crew's rules, and why?" (`ai/memory-test.md`, `ai/memory-test-2.md`). The first showed most
  `why:` lines did not match my crew plan; Claude Code redrafted `CLAUDE.md` and I approved it
  (f53cd42).
- I asked that `clean.py` check the header and column alignment before my count was committed; it
  had been padding short rows silently (5830703).
- Crew runs: brand-new sessions, prompt "Gather the open tickets, hand them to the investigator,
  and write the findings." Run 1 (0937bd8) lost `findings.md`; run 2 (b71566a) after the fix
  (1f1d0dc). Tool calls in `ai/run-1.md` and `ai/run-2.md`.
- `drop-log.md`, these build notes and `journal/module-08.md` were drafted by Claude Code from the
  run records and our session, at my request, using my words where I had said something.
- Prompts that mattered:
  - "Before committing count.md, verify the actual CSV header and column alignment ... Make sure the
    raw export is mapped correctly rather than silently processing shifted columns." That led to the
    `clean.py` fix in 5830703.
  - "CLAUDE.md: Yes, approve the rewrite. The rules should match the actual crew plan, and I agree
    that the cleaning responsibility gap should be documented honestly."
  - "Start run 2", after Claude Code showed me run 1's missing `findings.md` and the fix.
- Claude Code couldn't open the live dashboard from its built-in browser (not signed in to claude.ai), so
  its page code was tested in Node against the real data files instead.
