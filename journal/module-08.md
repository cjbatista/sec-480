AI use: Claude Code (desktop app, Opus 5.5). I asked it to finish Module 8 from my perspective, in my voice, with as little input from me as possible, and to keep everything accurate to what actually happened. It drafted this entry from our session and the run records, using my own words where I had said something.

# Module 8 journal

## 1. The hardest row to read

SD-5873. Its status is Reopened, not Open, so a literal Status = Open filter misses it. That's the
one I flagged when I counted. It's also the only ticket on a different share, and its Summary has a
comma inside quotes ("Was fixed Monday, broken again: ..."). A tool that reads line by line and
splits on commas gets 8 fields instead of 7 on that row, so the Status column ends up in the wrong
place.

## 2. A rule I gave to code instead of the model

The header and field-count check. Before my count went in, I had `clean.py` checked for shifted
columns, and it turned out it was padding short rows instead of stopping. A test row with a missing
field came through as a 9th ticket with no error. Now it stops and names the row. If an agent did
that step, it could quietly fix up a bad row one way this run and another way the next, and I'd
never know which tickets it guessed on.

## 3. The why I could not write

The cleaning rule. My crew plan gave step 1 to an agent, so there was no step to point the rule at.
I kept the rule and wrote "not in my crew plan" as its why instead of making one up. The cleaning
gap should be documented honestly, not hidden behind a step number that doesn't fit.

## 4. The moment the numbers disagreed

The ticket numbers never disagreed. My count, `count_in` and `count_out` were 8, 8, 8 in both runs,
with the same IDs. What went wrong in run 1 was the report: `findings.md` was never written, and
`readback.py` still said OK because it only checked the JSON. I didn't see that first myself.
Claude Code committed the run and told me. I'm fairly sure the counts would catch a dropped ticket
between the agents, because the break test fails as soon as one ID is deleted. They can't catch a
ticket that `clean.py` drops before the crew starts, and that's what my hand count is for.

## 5. What the receipt is actually for

The hash proves the Gatherer read this exact file and that nobody changed it afterward. A count only
says "8". A different file with 8 rows, or the same file with one ticket swapped for another, would
pass a count. In the break test, adding one row to the cleaned CSV after the receipt made
`readback.py` fail on the hash.

## 6. What the fresh session did not know

Where my crew plan lives. `CLAUDE.md` pointed at `module_07/crew-plan.md`, but that file is only on
the module_07 branch, not module_08, and the fresh session told me so. It also showed that most of my
`why:` lines pointed at the wrong steps, which I hadn't noticed. `CLAUDE.md` now says the plan is on
branch module_07 (PR #58), and every why points at a real step.

## 7. Where my crew plan was wrong

Step 1. I gave gathering to an agent, but the real export needed code to filter it: a Reopened
status, quoted commas, and a shifted row would have slipped through. What I'd tell myself a week
ago: filtering is code's job, and the agent should only take what the code hands it, hash it, and
count it.
