# Act 3: the chain

**Route:** GitHub to GitHub Actions and back, the second system from act 2.
**Prediction:** `prediction.md`, commit `cd6cfa7` at 10:37:50 EDT, before any of the chain existed.

## What it does

It checks a claim table against the evidence it quotes, using the rule act 4 sets for `critique.md`: every
`type` is `stated`, `inferred` or `unsupported`, `NO EVIDENCE` only on an `unsupported` row, and every quotation
findable verbatim in the evidence. I will use it on my own act 4 table and in Project 1.

| Step | What happens | What I saw |
|---|---|---|
| 1 | Claude Code pushes `module_03/chain/request.txt`, which names a table and an evidence folder | First push **rejected**. Second push accepted as `5975ee6` |
| 2 | The push triggers `.github/workflows/claim-check.yml` | Run `36014329185` started at 14:39:12Z, event `push`, head `5975ee6` |
| 3 | Actions checks out the branch and reads the table and the evidence | 3 evidence files: `auth.log` (20 lines), `handoff-note.md` (27), `intake.md` (34) |
| 4 | It finds the header by column name and parses the rows | 29 rows, the same count as `module_02/critique.md` |
| 5 | It checks each row's type and each backtick-quoted span | 9 pass, 20 fail |
| 6 | It writes `chain/out/report.md`, shows it on the run summary, and commits it back | Commit `abebbb6` by `github-actions[bot]`, pushed at 14:39:22Z. Run: Success |
| 7 | Claude Code pulls and reads the report | Row results identical to a local dry run on the same input |

The first real input was my module 2 `critique.md` against the module 2 handoff packet. The line to read is
the report's status line, `Status: SOME ROWS FAIL`, with `Rows parsed: 29` under it.

## What broke, and where

**Step 1, the push.** At 10:38:51 EDT git answered:

```
 ! [remote rejected] module_03 -> module_03 (Internal Server Error)
error: failed to push some refs to 'https://github.com/cjbatista/sec-480.git'
```

The commit existed locally and GitHub still had `cd6cfa7`. GitHub's status page said "All Systems
Operational". The same push, unchanged, was accepted 19 seconds later,
landing at 14:39:10Z by GitHub's activity log. The login was not the cause: the same credentials pushed the
workflow file on the retry.

**Nothing else broke.** The 20 failing rows are the table, not the chain. Their evidence cells hold references
instead of quotations, for example `same line as C2`, `the 19 failure lines` and `none`. Module 2 allowed that.
Act 4's rule does not, so under this module's rule that table would fail CP10 on those rows.

## Against the prediction

**The prediction was that step 2 would fail:** the push would not start `claim-check.yml`, because of the
filters or because the workflow and the request arrived in the same push. The reason given was that the whole
chain depends on Actions starting, so a run that never starts leaves nothing downstream to inspect.

**Step 2 did not fail.** The workflow and the request arrived in the same push, which was the exact case
predicted, and the run started at 14:39:12Z, 2 seconds after the push landed. The branch filter and the path
filter both matched.

**What failed was the step before it.** The reasoning was right that everything downstream depends on the
step before it. It was one step off about which crossing was fragile. The first crossing is my machine to
GitHub, not GitHub to Actions, and that one failed. It was not on the candidate list either: the step 1
candidate was a wrong path in the request, not a rejected push.

**It was not silent, but it was easy to miss.** Git did print the rejection. But a local commit looks exactly
like a pushed one in `git log`, and the only proof the push landed was `git ls-remote` showing the new commit on
GitHub. Every later step was checked the same way, against the other system, not against the step's own
report.

## Where a success message could not be trusted

- **The run is green when rows fail.** That is deliberate. The run fails only when the chain itself fails, such
  as a missing file or zero rows parsed. So "Success" means the check ran, not that the table passed. The status
  line and the row count say which.
- **Zero rows would look like a pass.** That is the reason the report prints `Rows parsed` and treats zero rows
  as a chain failure.
- **The checker is only as good as its misses.** A negative control ran locally on a five-row table:
  - an altered quotation, a type of `partially inferred`, and `NO EVIDENCE` on an `inferred` row all failed
  - the real quotation and a correct `NO EVIDENCE` passed
  - a request naming missing paths returned `CHAIN FAILED` and exit code 1
- **One annotation, harmless:** `actions/checkout@v4` targets Node.js 20, which is deprecated, so the runner
  forced it onto Node.js 24. This is the same warning act 2 recorded.
