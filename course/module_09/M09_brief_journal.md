<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# Technical Journal: ninth entry

**Where:** your `sec-480` repository, at `journal/module-09.md`
**Due:** Thursday 19 November, 9:00 pm, with the rest of the module.
**Length:** short. A few paragraphs, not an essay.

## What is being graded

Not whether you were right. Whether there is an entry, and whether each answer engages with the
question that was actually asked.

An answer that is two words, or the question pasted back, or an answer to a different question,
gets partial credit. A missing heading gets none. An honest answer saying a thing did not work
and why gets full credit.

## Using AI on this assignment

**Allowed:** AI may help you word the entry, tidy it, or ask you questions that help you remember.
**How:** the entry is about what happened to you this module. Add one line at the top:
`AI use: none`, or which tool you used and the prompt.
**Not allowed:** an entry about things that did not happen to you, a summary of the lab in place
of your answers, or your password, real or temporary, anywhere in the entry.
**Grade effect:** every entry is graded by the heading standard above, whoever typed it. An answer
that is not about your own work counts as an answer to a different question.

## This module's entry

Seven headings, a few sentences each. **An act is one of the numbered sections of the lab**, and
the labels below point back at those sections in `M09_lab_nothing-leaked-nothing-lost.md`.

1. **Finding it by hand.** Act 1. How long did it take to find the password in your export, and
   what in the row gave it away?

2. **Words, not symbols.** Act 1. What did you tell Claude about the pattern? Did its first
   `scrub_passwords.py` do what you described, and how did you know?

3. **The rule before the code.** Act 1. Did your `CLAUDE.md` rule go in before you asked for any
   code? If Claude read the raw export anyway, what happened, and what did you do?

4. **The first failure.** Act 2. What did `no_password_test.sh` print on the raw export? In your
   own words, why is a check that has never failed not yet proof?

5. **What `readback.py` could not see.** Act 3. Why does `nothing_dropped_test.sh` start from the
   raw export instead of the handoff? Use your own tickets to explain it.

6. **Where the pattern stops.** A user's own chosen password has no fixed form, so the pattern
   cannot find it. How would you keep one of those away from the crew?

7. **Beyond passwords.** Name one kind of sensitive data from a job, internship or class you know
   that should never reach an AI. How could code, not a rule, keep it out?

## What a good entry is not

Not a summary of the lab. Not a list of commands. Not a status report saying the work is
complete.

The test is whether someone reading it learns something they could not get from your files.
