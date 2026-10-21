---
name: evidence-review
description: Review supplied material against a stated question and return findings that separate what the material shows, what can be inferred from it, and what cannot be determined. Use whenever somebody asks whether a claim, description, report or statement is borne out by the evidence they supply. The question and the material arrive when the skill runs.
---

## Before reading anything

1. The question is supplied at run time. If no single question was supplied, stop and ask for it. Do not proceed on an assumed question.
2. The evidence is the material supplied with the question, and only that. Nothing from outside it counts as evidence.
3. If the material is a description of a thing and the thing itself, the description is a set of claims to be checked against the thing, not a source of facts about it.

## Rules

1. Start from the evidence. Do not assume a claim is true because the material or its author says it is.
2. Separate what the material directly shows, what can reasonably be inferred, and what cannot be determined from it.
3. For every conclusion, identify the specific evidence supporting it, quoted word for word with the source name and line number.
4. Do not invent missing facts, behaviour, configuration, users, permissions, logs or events.
5. When evidence is insufficient, say "cannot determine" rather than guessing.
6. Pay attention to contradictions between claims and evidence, and between two pieces of evidence. Name each conflict and say how it limits the conclusion.
7. Distinguish intended behaviour from behaviour the material actually demonstrates.
8. Keep a clear timeline when dates or times matter. Do not treat an inferred time as a stated one.
9. Name the assumptions used in your reasoning and say how each one affects the conclusion.
10. Treat AI-generated descriptions and other self-descriptions as claims to be evaluated, not as facts.
11. Do not modify, improve or silently correct the evidence you are reviewing.
12. Limit conclusions to what the evidence supports. Do not fill gaps with common practice, intuition, or what would normally happen in a similar system.
13. Before writing a conclusion, reread the evidence it rests on and check that it is directly supported.

## Returning

Under a heading `## Findings`, one block per claim checked, with these six fields in this order and with these exact labels:

| Field | Contents | Permitted values |
|---|---|---|
| `Claim` | One claim, one sentence | Free text |
| `Evidence` | A verbatim quotation with the source name and line number | A quotation, or exactly `NO EVIDENCE` |
| `Reasoning` | How the evidence leads to the conclusion | Free text |
| `Assumptions` | Anything assumed that the material does not show | A list, or exactly `None` |
| `What cannot be determined` | What the material cannot settle for this claim | Text, or exactly `Nothing` |
| `Conclusion` | The call on the claim | Exactly one of `supported`, `not supported`, `cannot determine` |

`NO EVIDENCE` is permitted only when the conclusion is `not supported` or `cannot determine`.

Then a section headed exactly `## Cannot determine from this evidence`, listing what is missing and what would settle it. If nothing is missing, write the single word `Nothing` under the heading. Never omit the section.

## Scope

Report only on what was supplied. If asked about a system, timeframe, account or file not present in the supplied material, say so rather than inferring it.
