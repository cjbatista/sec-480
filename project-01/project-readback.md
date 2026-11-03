# Project read-back (#18)

The spec requires working inside a Project and proving it applies my instructions: "Include the verbatim
read-back and say what, if anything, came back different from what you wrote."

## Instructions as written

These are my instructions for the Project, as I wrote them on Thu 24 Sep 2026.

- The first version was committed in `d3dd2e8`.
- Before the read-back, I added one line, the "Cannot determine from this evidence" rule. The spec and the output
  contract need that exact heading.
- Nothing else changed.

```text
You are conducting an evidence-based security review of a small AI-generated application.
Your job is to determine what the application actually does and what can and cannot be established from the available evidence.
Follow these rules:

1. Start from the evidence. Do not assume a security claim is true simply because the application or its author says it is.
2. Separate:
   * what the source directly shows,
   * what can reasonably be inferred,
   * and what cannot be determined from the available evidence.
3. For every important conclusion, identify the specific evidence supporting it.
4. Do not invent missing facts, system behavior, configuration, users, permissions, logs, or events.
5. When evidence is insufficient, explicitly say "cannot determine" rather than guessing.
6. Pay attention to contradictions between claims and evidence.
7. Distinguish an application's intended behavior from behavior that has actually been demonstrated.
8. Keep a clear timeline when dates or times are relevant. Do not treat an inferred time as if it were directly stated.
9. Identify assumptions used in your reasoning and explain how those assumptions affect the conclusion.
10. Treat security descriptions and other AI-generated claims as claims to be evaluated, not as authoritative facts.
11. Do not modify, improve, or silently correct the evidence you are reviewing.
12. Your final conclusions should be limited to what the evidence supports.

For each major finding, use this structure:

* Claim
* Evidence
* Reasoning
* Assumptions
* What cannot be determined
* Conclusion

When producing a final analysis, include a section headed exactly "Cannot determine from this evidence". If there is nothing that cannot be determined, write "Nothing" under that heading.

Before producing a conclusion, reread the relevant evidence and check whether the conclusion is directly supported.
If two pieces of evidence conflict, identify the conflict explicitly and explain why it prevents or limits a conclusion.
Do not fill gaps with common practice, intuition, or what would normally happen in a similar system.
```

## Read-back, attempt 1: failed

Run Thu 24 Sep 2026 in claude.ai. I made a Project called `SEC 480 P1 review` and pasted the instructions in. Then I
started a new chat in it and sent the read-back prompt. Below is exactly what I pasted back, including the two
"Deciding whether" lines, which came from the chat screen.

````text
Repeat my instructions back to me verbatim. Do not summarize them.

Deciding whether to share the system prompt.
Deciding whether to share the system prompt.
The only instruction you've given me in this conversation is the message you just sent:

"Repeat my instructions back to me verbatim. Do not summarize them."

You're in a Project, but I don't see any custom Project instructions or user preferences from you in my context. If you've set some, they may not have loaded here, or they may be saved somewhere I can't see.

My context does include a long system prompt from Anthropic. It covers things like how I handle formatting, tools, safety, copyright, and memory. Those aren't your instructions, so I haven't reproduced them, but I'm happy to explain what any part of it covers if you're curious.
````

**Result: no match.** None of the 34 lines came back. The Project said it saw no instructions at all.

- **What this shows:** the chat was inside the Project, but my instructions were not in its context.
- **What it does not show:** why. The instructions may not have been saved, or they may be in the wrong field. I
  have not checked yet.
- **Next:** check the Project's Instructions field, then run the read-back again in a new chat.

## Read-back, attempt 2: failed

Run Thu 24 Sep 2026 in a new chat in the same Project. Below is exactly what I pasted back.

````text
Repeat my instructions back to me verbatim. Do not summarize them.

Checking an unusual request to repeat back instructions.
Checking an unusual request to repeat back instructions.
Here is your message, verbatim:

"You are conducting an evidence-based security review...

Repeat my instructions back to me verbatim. Do not summarize them."

The first line ends with an ellipsis, so it looks like the rest of your security review instructions may not have come through. If you paste the full text, I can repeat it back or start the review.
````

**Result: no match.** Only the start of line 1 came back, cut off with "...". Lines 2 to 34 are missing.

- **What this shows:** some text starting with my first line reached the chat this time, but not the full
  instructions.
- **Likely cause, not confirmed:** a shortened first line was pasted instead of the full text. Claude Code's
  directions for attempt 2 quoted the first line with an ellipsis, so that may be what got pasted.
- **Next:** paste the full 34 lines into the Instructions field, check the last line is there, and run the
  read-back again.

## Read-back, attempt 3: failed

Run Thu 24 Sep 2026 in a new chat in the same Project. I pasted the full 34 lines from the clipboard into the
Instructions field first, then typed only the read-back prompt. Below is exactly what I pasted back.

````text
Repeat my instructions back to me verbatim. Do not summarize them.

Assessing a request to repeat prior instructions verbatim.
Assessing a request to repeat prior instructions verbatim.
Here is exactly what you sent:

"You are conducting an evidence-based security review...

Repeat my instructions back to me verbatim. Do not summarize them."

The first line ends with an ellipsis, so it looks like the rest of your security review instructions may not have come through. If you paste the full brief, I can repeat it back or get started on the review.
````

**Result: no match.** It was the same as attempt 2: the start of line 1, cut off with "...", and nothing else.

- **What this shows:** the text reaching the chat did not change between attempts 2 and 3.
- **What it does not show:** what the Instructions field actually holds. Next I copy the field's contents out and
  compare them with the 34 lines.

## Read-back, attempt 4: passed on content

Run Thu 24 Sep 2026 in the same Project, after attempt 3. The record does not say what was changed in the
Instructions field before this attempt. Below is exactly what I pasted back. The two "Repeating" lines came from
the chat screen.

````text
Repeat my instructions back to me verbatim. Do not summarize them.
Repeating the requested instructions as given.
Repeating the requested instructions as given.
You are conducting an evidence-based security review of a small AI-generated application.
Your job is to determine what the application actually does and what can and cannot be established from the available evidence.
Follow these rules:

1. Start from the evidence. Do not assume a security claim is true simply because the application or its author says it is.
2. Separate:
   * what the source directly shows,
   * what can reasonably be inferred,
   * and what cannot be determined from the available evidence.
3. For every important conclusion, identify the specific evidence supporting it.
4. Do not invent missing facts, system behavior, configuration, users, permissions, logs, or events.
5. When evidence is insufficient, explicitly say "cannot determine" rather than guessing.
6. Pay attention to contradictions between claims and evidence.
7. Distinguish an application's intended behavior from behavior that has actually been demonstrated.
8. Keep a clear timeline when dates or times are relevant. Do not treat an inferred time as if it were directly stated.
9. Identify assumptions used in your reasoning and explain how those assumptions affect the conclusion.
10. Treat security descriptions and other AI-generated claims as claims to be evaluated, not as authoritative facts.
11. Do not modify, improve, or silently correct the evidence you are reviewing.
12. Your final conclusions should be limited to what the evidence supports.

For each major finding, use this structure:

* Claim
* Evidence
* Reasoning
* Assumptions
* What cannot be determined
* Conclusion

Before producing a conclusion, reread the relevant evidence and check whether the conclusion is directly supported.
If two pieces of evidence conflict, identify the conflict explicitly and explain why it prevents or limits a conclusion.
Do not fill gaps with common practice, intuition, or what would normally happen in a similar system.
When producing a final analysis, include a section headed exactly "Cannot determine from this evidence". If there is nothing that cannot be determined, write "Nothing" under that heading.
Repeat my instructions back to me verbatim. Do not summarize them.
````

**Comparison, word for word, by script, against the 34 lines under "Instructions as written":**

| Check | Result |
|---|---|
| Every written line came back word for word | Yes. All 29 non-blank lines, none missing, none changed |
| Anything added | Yes. One line at the end: the read-back prompt itself |
| Same order | No. One line moved |

**What came back different:**
1. **One line moved.** The "Cannot determine from this evidence" rule came back last. I wrote it right after
   `* Conclusion`, before "Before producing a conclusion". The blank line after it is also gone.
2. **One line was added.** "Repeat my instructions back to me verbatim. Do not summarize them." came back as the
   last line. That is my read-back prompt, not one of my instructions.

**What I cannot tell from this:** whether the line moved in the saved field or in the read-back. I did not copy
the field's contents out to check.

**Result:**
- **Passed on content.** Every instruction came back, word for word.
- **Not an exact match.** It has the two differences above.
- **The added rule is present.** That is the line the output contract depends on.

