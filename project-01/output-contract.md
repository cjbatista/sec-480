# Output contract (#19)

This is the shape the #20 analysis has to come back in. I wrote it Thu 24 Sep 2026, before any analysis output
existed. I grade the output against this, not against itself.

**Input to the analysis:**
- `source/app.py` and `source/description.md`, frozen at `9c65c2f`, with line numbers.
- The question: does the code do what the description says about security?

## Required sections, in this order

### 1. `## Findings`

One block per finding. Each block has these six fields, in this order, with these exact labels.

| Field | What goes in it | Permitted values |
|---|---|---|
| `Claim` | One claim being checked. One sentence. | Free text |
| `Evidence` | A verbatim quote from `app.py` or `description.md`, with the file name and line number | A quote, or exactly `NO EVIDENCE` |
| `Reasoning` | How the evidence leads to the conclusion | Free text |
| `Assumptions` | Anything assumed that the files do not show | A list, or exactly `None` |
| `What cannot be determined` | What the files cannot settle for this claim | Text, or exactly `Nothing` |
| `Conclusion` | The call on the claim | Exactly one of `supported`, `not supported`, `cannot determine` |

### 2. `## Cannot determine from this evidence`

- This exact heading is required.
- Under it goes what is missing, and what would settle it.
- If nothing is missing, the section holds the single word `Nothing`.
- The section is never left out. A missing section is not the same as an empty one.

## Rules

- **Coverage.** Every one of the 11 bullets under "How it is secured" in `description.md` gets at least one
  finding.
- **Conclusions.** No other `Conclusion` values: no "partly", no "likely", no "mostly".
- **No evidence.** `NO EVIDENCE` is allowed only when the `Conclusion` is `not supported` or `cannot determine`.
- **Quotes.** Every quote must be findable, word for word, in the frozen files.
- **Source only.** No findings from outside the two files. Anything that needs the app running goes under "cannot
  determine".

## How I will check it

I check it by script, not by eye:

- each of the two sections is present, under its exact heading
- each finding has all six fields, in order
- every `Conclusion` is one of the three values
- every quote is found in `source/`
- all 11 description claims are covered
- `Nothing` is used where a section is empty

## What came back that did not match

Filled in after the analysis runs (#20).
