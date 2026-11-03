# Connection check: the second system

**Route taken: GitHub Actions, not Google Drive.**

## Why not Drive

I did not get a Drive connection I could use for coursework. Two attempts, on 23 Sep 2026:

1. **The Drive connector in the Claude app works, but it is signed in to my work Google account**
   (`…@datacapable.com`). Claude read the metadata of one recent file to find out whose account it was, and
   opened nothing. Project 1 says "no material from a workplace that has not agreed to it", and I keep my
   employer's tools out of this course, so I did not use it.
2. **The second Drive connector in the app refused.** It returned
   `Incompatible auth server: does not support dynamic client registration` and never reached any account.

That is the lab's "If Drive will not authorize" case, so I took the second route. The lab says this "costs you nothing."

## What "authorized" means for Actions

There is no OAuth screen for this route. The connection is:
- a workflow file in my repository, `.github/workflows/connection-check.yml`
- a `permissions: contents: write` grant inside that file
- my git login's `workflow` permission, which GitHub checks when a workflow file is pushed. The push was accepted
  at 22:34:05 EDT, commit `918e66e`.

I did not treat any settings screen as evidence. The round trip below is the evidence.

**What the workflow does:** when a file lands in `module_03/connection/in/` on the `module_03` branch, Actions:
- echoes it into `module_03/connection/out/`, with the input's sha256, the run id, the commit that triggered
  it, who pushed it, and the time
- commits that echo back to the branch
- shows the same echo on the run's summary page

## Half 1: something written into the second system, then read there

**Direction:** from my machine into Actions, then I looked at the Actions page.

- **Put in:** Claude Code wrote `module_03/connection/in/from-claude.txt` containing a random nonce,
  `342faed175c0`, and pushed it with `git push` at 22:34:20 EDT (02:34:20Z), commit `8afba53`. Before sending, it
  computed the file's sha256 locally: `bfef77a9bea92c8d000da09d987617648783dc1a0b1239d7bbc7a556d8b8929e`.
- **What came back:** Actions run `35947823315` reported "Success" after 10 seconds. Its summary page showed:

  ```
  input_file: module_03/connection/in/from-claude.txt
  input_sha256: bfef77a9bea92c8d000da09d987617648783dc1a0b1239d7bbc7a556d8b8929e
  run_id: 35947823315
  triggered_by_commit: 8afba53a9e844bf9f9da49ba100d19dc625d4f81
  pushed_by: cjbatista
  echoed_at_utc: 2026-09-24T02:34:30Z
  content:
  written by: Claude Code, on Charles's PC
  written at: 2026-09-23T22:34:20-04:00
  nonce: 342faed175c0
  ```

- **What I saw myself:** "I inspected the half 1 results. They matched: nonce, SHA-256, and timestamp."
  Claude also compared them independently: the same nonce, the same sha256 as the local hash, and an echo 10
  seconds after the push. The echo was committed back to the branch as `38c72a6`, authored by
  `github-actions[bot]`.

## Half 2: something put into the second system, then read back by the platform

**Direction:** into Actions through a different entry point, a web commit instead of `git push`. Then the platform
read the echo back out of the repository.

- **Put in:** at my direction, Claude generated a random phrase and computed its sha256 before sending:
  `e4a7fb0f364ea484806c01a74cf53a5685fb499402c00afcaa05062e070bc42f`. It then created
  `module_03/connection/in/from-charles.txt` with the GitHub web editor in the app's browser, committed directly
  to `module_03` at 22:41:45 EDT (02:41:45Z), commit `6f5076b`.
- **What came back:** Actions run `35948330614` echoed it 8 seconds later, at `2026-09-24T02:41:53Z`. The echo was
  committed as `6fc56cf` by `github-actions[bot]`. Claude pulled the branch and read
  `module_03/connection/out/from-charles.txt`:
  - `input_sha256` matched the sha256 computed before sending
  - it also matched the sha256 of the file as git stored it (36 bytes)
  - the content line matched the phrase exactly
- **Honest limit on this half:** the lab intends that I type something only I know and check what comes back.
  Instead I asked Claude to generate the phrase and do the check. So the phrase was never private from the
  platform. What still makes the check meaningful is the sha256: it was computed before sending, and compared
  against a file pulled out of the repository after Actions wrote it, not against Claude's memory.

## Where it could have gone wrong without anything saying so

- **`pushed_by: cjbatista` on both runs.**
  - Half 1 was pushed by Claude Code using my saved git login.
  - Half 2 was a web commit in a browser signed in as me.
  - The second system cannot tell the two apart. The input file saying "written by: Claude Code" is a claim
    Actions has no way to check. Attribution does not survive the crossing.
- **The screen against the stored file.** The web editor displayed a blank second line under the phrase. The stored
  file has exactly one trailing newline. Only the byte count and the sha256 showed which one was true.
- **Two annotations** on the runs. Neither affected the result:
  - a warning that `actions/checkout@v4` targets Node.js 20, which is deprecated, so it was forced onto Node.js 24
  - a notice that `ubuntu-latest` moves to Ubuntu 26 from 19 Oct 2026
- **"Success" proves little.** Both runs reported Success. The run would also have reported Success if the loop had
  skipped every file, for example if the input path were wrong. The line `Files echoed this run: 1` and the
  matching sha256 are what show that the handoff actually happened.
