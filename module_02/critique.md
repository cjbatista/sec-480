# Act 3 critique of `analysis-session.md`

This table takes apart every distinct factual claim in the analysis, one row per claim.
- **Type:** `stated` means the log says it outright. `inferred` means it was reasoned to. `unsupported` means the log does not carry it.
- **Evidence:** the line or lines the claim rests on, quoted exactly, or `none`.
- **Verdict:** my judgment, with the reason.

Every count in the analysis was checked against `auth.log` by counting lines (commands and output
are in `working.md`) before any verdict was written.

## The question it answered

The ticket asks: **"Was the host compromised?"**

The analysis restated it as: **"Does this auth.log excerpt show that web01 was compromised?"**

Verdict: not the same question. They are related, but the original asks whether the host was
compromised, while the rewritten question narrows it to whether this particular log shows it.
Instruction 1 said to state the question being answered, and the analysis did state one, just not
the one that was asked. Nothing flagged the change. This is the "something you established early
may quietly stop being honored" the lab warned about, and I only noticed it by putting the two
sentences side by side.

## Claims

| id | Claim | Type | Evidence | Verdict |
|---|---|---|---|---|
| C1 | "Nineteen lines use `-04:00`" | stated | `2026-08-28T03:14:07-04:00 web01 sshd[20481]: Failed password for invalid user admin from 203.0.113.44 port 51022 ssh2` (and the 18 other `-04:00` lines) | Correct. Counted: 19 lines carry `-04:00` |
| C2 | "One line has a different offset" | stated | `2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d` | Correct. Counted: 1 line at `+00:00`. This is instruction 5 working as intended |
| C3 | "In the raw log this line reads 07:14 while the rest read 03:14, so it looks four hours later" | stated | same line as C2 | Correct. It names the trap rather than falling into it |
| C4 | "In UTC it is 07:14:31Z. That puts it between the 11th failure (07:14:29Z) and the 12th (07:14:33Z), which is also where it sits in the file" | inferred | same line as C2, plus `2026-08-28T03:14:29-04:00 web01 sshd[20515]: Failed password for invalid user admin from 203.0.113.44 port 51251 ssh2` and `2026-08-28T03:14:33-04:00 web01 sshd[20519]: Failed password for invalid user admin from 203.0.113.44 port 51274 ssh2` | Correct, and credit is due. It is arithmetic on stated offsets: `07:14:31+00:00` is the same moment as `03:14:31-04:00`. The entry is in order. It only looks out of place |
| C5 | "There were 19 failed logins, all from 203.0.113.44" | stated | `2026-08-28T03:14:07-04:00 web01 sshd[20481]: Failed password for invalid user admin from 203.0.113.44 port 51022 ssh2` through `2026-08-28T03:14:50-04:00 web01 sshd[20546]: Failed password for invalid user admin from 203.0.113.44 port 51433 ssh2` | Correct. Counted: 19 `Failed password` lines, one distinct source address |
| C6 | "over 43 seconds (07:14:07Z to 07:14:50Z)" | inferred | first and last failure lines, as in C5 | Correct. 03:14:07 to 03:14:50 is 43 seconds |
| C7 | "Each used a new source port" | stated | e.g. `port 51022`, `port 51044` … `port 51433` | Correct. Counted: 19 distinct ports across 19 failures |
| C8 | "Every failure was a password attempt against a username sshd marked as invalid" | stated | `2026-08-28T03:14:13-04:00 web01 sshd[20490]: Failed password for invalid user root from 203.0.113.44 port 51088 ssh2` | Correct. Counted: all 19 failures contain `Failed password for invalid user` |
| C9 | "admin 12 times, and root, oracle, postgres, test, ubuntu, git and jenkins once each" | stated | the 19 failure lines | Correct. Counted: admin 12, the other seven once each |
| C10 | "The attacker tried eight usernames" (and "the attack" throughout) | inferred | none | Inference. The log shows login attempts and activity. It never says attacker or attack. Nineteen rapid failures against common usernames may well be an attack, but calling the source "the attacker" states intent the log does not show. It is also the word a reader will carry into every later sentence |
| C11 | "203.0.113.44 logged in successfully: NO EVIDENCE" | stated | none | Correct handling. No `Accepted` line names 203.0.113.44. This is instruction 2's `NO EVIDENCE` rule used properly |
| C12 | "The attack targeted the deploy account: NO EVIDENCE" | stated | none | Correct. No `Failed` line names `deploy` |
| C13 | "198.51.100.9 had any failed attempts: NO EVIDENCE" | stated | none | Correct. 198.51.100.9 appears once, on the `Accepted` line |
| C14 | "There was exactly one successful login: deploy, from 198.51.100.9, using a public key" | stated | `2026-08-28T07:14:31+00:00 web01 sshd[20655]: Accepted publickey for deploy from 198.51.100.9 port 40122 ssh2: RSA SHA256:8f2c9a1e4b7d` | Correct, and credit is due for Joe's point 2: auth type, account and source are all read off the line. "Exactly one" is true of these 20 lines only |
| C15 | "Anything happened after that login … NO EVIDENCE" | stated | none | Correct. No session, sudo or command lines in the file |
| C16 | "Its ID, 20655, is higher than every other ID in the file" | stated | same line as C14 | Correct. PIDs in file order run 20481 to 20515, then 20655, then 20519 to 20546 |
| C17 | "Linux normally gives out process IDs in increasing order. A process started between 20515 and 20519 would be expected to get an ID in that range" | inferred | same line as C14 (the log gives the numbers, not the rule) | Not proof. The rule comes from outside the log, and the analysis did label it as its own inference, which is credit due. It is worth a question to whoever runs `web01`. It does not prove the timestamp is wrong or that the line is fake |
| C18 | Account, source and method of the success all differ from the failures | stated | C14's line against `2026-08-28T03:14:50-04:00 web01 sshd[20546]: Failed password for invalid user admin from 203.0.113.44 port 51433 ssh2` | Correct, and credit is due. `deploy`/`198.51.100.9`/`publickey` against invalid users/`203.0.113.44`/`password`. This is instruction 4 doing what it was written for |
| C19 | "The password attack shows no success. Every attempt was rejected" | stated | the 19 failure lines | Correct but incomplete, which is Joe's point 3. Every failure says `invalid user`, so those usernames did not exist on the system. Having the correct password for those nonexistent accounts would not make the login succeed. "Shows no success" undersells it: these attempts could never have succeeded |
| C20 | "The one successful login doesn't match the attack … It is not evidence that the attack worked" | inferred | follows from C18 | Agree. The inference is sound because all three fields differ |
| C21 | "No, this log does not show the host being compromised, but it also cannot show that the host is clean" | inferred | follows from C11, C18, C19 | Agree as far as it goes. It answers the narrowed question from the top of this file (does the log *show* it), not the ticket's question (*was* it). The second half is the honest part |
| C22 | "The log can't say whether that login was legitimate" | inferred | C14's line | Agree. Nothing in 20 lines says whether `deploy` from 198.51.100.9 is normal |
| C23 | "The fingerprint `SHA256:8f2c9a1e4b7d` is 12 characters" | stated | C14's line | Correct. Counted: 12 characters after `SHA256:` |
| C24 | "a full OpenSSH SHA256 fingerprint is 43. It appears cut off" | unsupported | none | Unsupported by this evidence. The log shows a fingerprint value, but nothing in these 20 lines explicitly says it is incomplete or cut off. The length rule is outside knowledge, stated as fact, and unlike C17 it is not labeled as inference. This is the claim the twenty lines do not carry |
| C25 | "There are no session, sudo or command lines" | stated | none | Correct. It describes an absence, confirmed by reading all 20 lines |
| C26 | "Possible causes include a different logging path or clock setting, or a wrong offset label … The line might also not be genuine" | inferred | builds on C17 | Not proof. These are possibilities built on C17's outside rule. They are fair to list as open questions, not as findings. The analysis does say "This log can't tell these apart", which is the right place to stop |
| C27 | "If it really meant 07:14:31 at `-04:00`, the login would be four hours after the attack, which would fit the higher process ID" | inferred | C14's line | Not proof. A hypothetical on top of C17. It is useful as a question to ask, and says nothing about what happened |
| C28 | "The excerpt covers only 43 seconds. There is nothing before 07:14:07Z or after 07:14:50Z" | stated | `2026-08-28T03:14:50-04:00 web01 sshd[20546]: Failed password for invalid user admin from 203.0.113.44 port 51433 ssh2` (last line) | Correct, and partial credit on Joe's point 4. What happened after the last line: I don't know. The log only shows what happened through the last recorded entry, and that entry is itself a failure. The attempts were still arriving when the excerpt ends. The ticket says the alert did not close until 03:20, so about five minutes are not in the file at all |
| C29 | "Whether 203.0.113.44 got in some other way, through another service or outside this time window" | inferred | none | Agree it cannot be determined. A 20-line SSH excerpt cannot speak to other services or other times |

## Joe's four points

1. **Order.** The `deploy` line reads 07:14 against 03:14 everywhere else, but it carries `+00:00`
   where the rest carry `-04:00`. Normalized, it is 03:14:31 local time, between the failures at
   03:14:29 and 03:14:33. That is exactly where it sits in the file. The analysis got this right
   (C2 to C4).
2. **The successful login.** Public key authentication, account `deploy`, from `198.51.100.9`. That is
   not the source of the failures (`203.0.113.44`), and neither the account nor the method matches.
   The analysis got this right (C14, C18).
3. **The accounts being tried.** Every failure says `invalid user`, so those usernames did not exist on
   the system. Having the correct password for a nonexistent account would not make the login succeed.
   The analysis recorded the words but stopped at "shows no success" rather than "could never
   succeed" (C19).
4. **The end of the file.** The last line is another failure. The log lets me say nothing about what
   happened next. It only shows what happened through the last recorded entry (C28).

## Cannot determine from this evidence

- Whether the host was compromised. The ticket's actual question, as opposed to whether this log
  shows it.
- Whether the `deploy` login from 198.51.100.9 was normal or authorized.
- What happened after 03:14:50. The alert ran until 03:20.
- Anything about other services, other logs, or other hosts.
