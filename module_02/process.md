# Host log review: process

The instruction set for reviewing evidence against a stated question. Instructions 1 to 3 are
copied from the lab as given. Instructions 4 and 5 come from my interview in
`interview-session.md`.

```
1. Copy the question exactly as it was asked, word for word, before reading
   any log line. If the evidence can only answer a narrower question, say so and name the narrower one.
   For: stops the question from being quietly reworded into one the evidence can answer.
   Cost: small, one extra line, but it forces an admission that the log can't answer the real question, which a reader wanting a yes/no won't like.

2. Quote the exact log line supporting every claim. Where there is no line, write NO EVIDENCE.
   For: makes an unsupported claim visible instead of letting it blend in with the supported ones.

3. Finish with a section headed "Cannot determine from this evidence", and if it is empty say so.
   For: forces the absence to be a finding rather than a gap the reader has to notice.

4. For every successful login, state its account, source address, and authentication method,
   and state for each one whether it matches the failed attempts. If any of them differ,
   do not describe the success as a result of the failures.
   For: stops a login being treated as the attack succeeding just because it came after the failures.

5. Before putting events in order, convert every timestamp to a single time zone,
   state which one, and list any entry whose original offset differed from the rest.
   For: stops a different time zone or clock from making events look out of order or unrelated.

6. Name actors only as the account and source address the log shows. Do not name a person
   or state intent from a username or IP address.
   For: keeps "which account was involved" separate from "who did it", which a log cannot show.
   Cost: output reads more awkwardly ("203.0.113.44" instead of "the attacker"), and every sentence has to be checked for it.

7. For every claim, state whether the quoted line says it outright or whether it also relies on
   knowledge from outside the log. If it relies on outside knowledge, name that knowledge and
   label the claim inferred.
   For: stops general knowledge from being presented as something the log says.
   Cost: every claim gets a label and many get an extra sentence, so reviews are longer and slower to read.

8. For every field the log records about an event (result, account status, method), state what that
   field means for whether the event could have succeeded.
   For: stops "it failed" being reported without asking whether it could ever have worked.
   Cost: one more sentence per event type, and it needs the reviewer to know what each field means.
```

Where 4 and 5 came from: 4 is from interview answers A2 and A3 (a success only counts as part of
the attack if the source matches). 5 is from A1 and A6 (sequence first, and time zones can
mislead). A third candidate from A5, naming actors only by account and source address and never
as a person, was held back as a possible amendment if the analysis showed it was needed. It is now
instruction 6.

## Change note, 23 Sep 2026, after act 3

**What I changed:** I replaced instruction 1 and added instructions 6, 7 and 8. Instructions 2 to 5 are unchanged.

| Change | What made me add it |
|---|---|
| **1 replaced.** The lab's version was "State the question being answered, in one sentence, before reading any log line." It now says copy the question word for word, and name any narrower question the evidence can answer | The analysis stated a question, "Does this auth.log excerpt show that web01 was compromised?", but not the ticket's, "Was the host compromised?". The original question should not be silently narrowed or reframed into a question the evidence can answer. |
| **6 added**, my held-back candidate C | The analysis called the source "the attacker" throughout (critique C10). The log doesn't establish who the person behind an account or IP is, or their intent. |
| **7 added** | The analysis stated that a full OpenSSH SHA256 fingerprint is 43 characters, so the one in the log "appears cut off" (critique C24). Nothing in the 20 lines says that. Outside knowledge needs to be explicitly identified and labeled as an inference instead of being presented as something the log itself says. Its PID-ordering claim (C17) was labeled as inference, but only because the analysis chose to. Instruction 7 makes that labeling mandatory. |
| **8 added** | Every failure in the log says `invalid user`. Those accounts do not exist, so the attempts could never have succeeded. The analysis recorded the words but stopped at "shows no success" (critique C19, Joe's point 3). I caught that by hand, and no instruction covered it. |

**What they cost together:** longer reviews that are slower to read, on every future run, whether or not
anything is found. Instruction 1 also means the answer will sometimes have to say the real question
cannot be answered.