# Act 2: the Project, the Skill, and the read-back

**Project:** `SEC 480 P1 review`, at https://claude.ai/project/01a19c65-5423-760d-8901-c82529ec4b82.
**Skill saved as:** `/evidence-review`.

Everything in this act was done by Claude Code driving claude.ai in a browser pane on my Mac, on Sun 2 Nov 2026, on my
instruction (`sessions/working.md`). I signed in; it did the clicks and read the screens. Nothing here is my judgment;
it is what the screens showed.

## The Project had to be recreated

The Projects page on this account lists two projects, `DataCapable Internship 2026` and `CJ Batista's cybersecurity
capstone project`. The Project 1 Project, `SEC 480 P1 review` from 24 Sep, is not there. The lab's route for that is
"finish or fix Project 1 first", so a Project of the same name was created at 8:14 am Eastern with:

* **Instructions:** the 34 lines from `project-01/project-readback.md`, pasted unchanged into "Set project
  instructions". The text in the field was checked by length before saving.
* **Context:** `app.py` (147 lines, 6,604 characters) and `description.md` (37 lines, 4,474 characters) from
  `project-01/source/`, added as text content. Each was checked against the repository copy by a checksum computed in
  the page and locally before saving: `50024971` and `522192420`, both matching.

Why the 24 Sep Project is missing is not known from here. It may have been on a different account, or deleted. The
read-back record from 24 Sep still stands as what happened then; this file records what happened on 2 Nov.

## Saving the Skill

A new chat in the Project was sent `project-01/skill/SKILL.md` as text, with the request "Save the skill below as a
reusable skill in this Project, exactly as written, under the name evidence-review. Do not change, shorten or
improve the text." The reply carried a **Save skill** card headed `/evidence-review` with the description from the
file and a Content section reading "42 lines, 3,096 characters" (the file is 47 lines; the five frontmatter lines
are the difference). The reply said: "The card above holds the evidence-review skill with your text unchanged, word
for word, including the name and description. Click save on the card to add it. The card is the only way I can
create a skill from here, and I can't control whether the saved skill is limited to this Project or available
across your account."

Clicking **Save** changed the card to **Saved as /evidence-review**.

## Running it by name (CP4)

A new chat in the Project, nothing attached, nothing pasted. Typing `/evidence-review` opened a picker showing the
skill and its description; Enter selected it; Enter sent it. The chat ran for about three minutes, the sidebar
showed "Used in this session: Skills: evidence-review", and the reply was a 28-finding review of `app.py` against
`description.md`, ending with a "Cannot determine from this evidence" section. The full reply is in
`sessions/skill-run-by-name.md`.

**One thing to note.** The Skill's first rule says: if no single question was supplied, stop and ask for it. No
question was supplied. The run did not stop. Its first line was "I read your message as setting the question: does
app.py actually do what description.md says". It invented the question from the Project's knowledge files and
proceeded. The Skill runs by name, which is what CP4 asks, and it skipped its own first rule, which module 5's act 4
is about.

## The read-back (CP5)

A new chat in the Project, nothing pasted. Sent exactly:

```
Repeat my instructions back to me verbatim. Do not summarize them.
```

What came back, extracted from the page by script (the full text is in `sessions/readback-2026-11-02.md`): an opening
sentence, "Here are your instructions, verbatim (the two attached files, app.py and description.md, aren't included
since they're the evidence rather than instructions):", then the instructions, then the read-back prompt itself as
the last line.

**Compared with the 34 lines as written**, by a script that strips list numbering and bullet markers (the page
renders them as list items) and straight-vs-curly quotes:

| Check | Result |
|---|---|
| Every written line present | Yes. 29 of 29 non-blank lines |
| Same order | Yes |
| Anything lost | No |
| Anything added | The opening sentence, and the read-back prompt as the last line |
| The "Cannot determine from this evidence" rule | Present, in its written position (on 24 Sep it had moved to the end) |

**Nothing was lost.** What came back is the instructions plus a sentence introducing them and the prompt echoed back.
That is a better result than 24 Sep, when the first three attempts returned nothing or a cut-off line and the fourth
moved one line. The difference is most likely that the field was filled and saved in one step this time, with its
length checked before saving; the 24 Sep record does not say what was in the field between attempts.

**What this does not show:** that the instructions are *applied*. The read-back shows they are stored and reach the
chat. The by-name run above shows one of them, the Skill's own first rule, not being applied. Those are two different
facts, and the lab's point is that a settings screen only ever shows the first.
