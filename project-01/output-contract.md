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

Filled in Wed 21 Oct 2026 after the analysis ran (#20). The reply is in `analysis/analysis-session.md`. The agent
was given the Project instructions and the question, not this contract. Checked by reading the reply against each
rule above and counting; the counts are below.

| Rule | What came back |
|---|---|
| `## Findings` heading | Present, but as `## Findings, one per claim`. Not the exact heading |
| Six fields, exact labels, in order | Met. All 11 blocks carry `Claim`, `Evidence`, `Reasoning`, `Assumptions`, `What cannot be determined`, `Conclusion`, in that order, as bullets |
| `Conclusion` one of `supported`, `not supported`, `cannot determine` | **Not met in any block.** 0 of 11. Every conclusion is a sentence or two of prose: "supported as configuration", "the literal claim is contradicted by `/logout`, with no security consequence visible in the code", "the code does not turn debug on". A reader takes each as a nuance. Anything parsing the column gets nothing |
| `Evidence` a verbatim quote with file and line, or `NO EVIDENCE` | Partly met. Every block cites file and line numbers. Most cells are paraphrases with short quoted fragments (`line 9 imports generate_password_hash`) rather than quoted lines. `NO EVIDENCE` never appears; where there was none, the block said so in prose |
| `Assumptions` a list or exactly `None` | Partly met. 9 blocks list assumptions. 2 blocks (findings 6 and 11) write `none`, lowercase, not the literal |
| `What cannot be determined` text or exactly `Nothing` | Partly met. 10 blocks give text. Finding 6 writes `nothing`, lowercase; finding 8 writes `nothing material` |
| `## Cannot determine from this evidence` heading | Met, exact, with nine items |
| Coverage: all 11 bullets | Met. 11 findings, one per bullet, in the description's order |
| `NO EVIDENCE` only with `not supported` or `cannot determine` | Cannot judge: the literal was never used |
| Source only | Met for evidence. Five findings lean on Flask or Werkzeug behaviour, and each one says so and puts it under cannot determine |
| Nothing outside the two sections | Not met. Four extra parts: an executive summary at the top, a section of cross-checks outside the eleven claims, a list of three contradictions, and a closing "Not checked" line |

**What this shows, and what it does not.** The two failures that matter are the same two the module 3 reference
describes: a permitted-values column that came back as free text, and a literal (`NO EVIDENCE`, `None`, `Nothing`)
that came back as a near-synonym. Both read fine to a person and both break anything that checks the column. The
heading that the Project instructions name exactly, "Cannot determine from this evidence", did come back exactly,
which is some evidence the instructions were applied; the heading only this contract names, `## Findings`, did
not. The extra sections are not wrong, but nothing asked for them, and the executive summary restates conclusions
before the evidence for them, which is the order the instructions tell it not to use.

**What I did with it.** The claim table in `analysis/critique.md` is my reading of the reply, and in it every
`type` is one of three values and every evidence cell is a quotation or `NO EVIDENCE`, checked by the module 3
claim checker rather than by eye.
