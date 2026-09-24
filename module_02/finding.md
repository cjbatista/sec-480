# SD-4471: was web01 compromised?

**For:** Priya Raghunathan, Infrastructure
**From:** Charles Batista
**Date:** 23 Sep 2026

## Short answer

These twenty lines do not show that anyone got in. They also cannot show that nobody did. Answering
your question properly needs more than was preserved, and the list is at the end.

## What the log supports

- **The burst was 19 failed SSH logins from one address, 203.0.113.44, over 43 seconds (03:14:07 to
  03:14:50).** Every one was a password attempt.
- **None of those attempts could have worked.** Every one was against a username that does not exist
  on web01: `admin` twelve times, and `root`, `oracle`, `postgres`, `test`, `ubuntu`, `git` and `jenkins`
  once each. The right password cannot open an account that isn't there.
- **There was one successful login, and it does not match the failures.** It was the `deploy` account,
  from a different address (198.51.100.9), using a key rather than a password, at 03:14:31, in the
  middle of the burst. The log writes that one line in a different time zone, so it looks four hours
  later than it was. Converted to the same clock, it falls between two of the failures.

## What it does not support

- That the failed attempts led to the successful login. The account, the address and the method all
  differ.
- That the address trying passwords belongs to any particular person, or tells us their intent. The log
  shows addresses and account names, not people.
- Anything about what the `deploy` login did once it was in. There is no record of it after that line.
- One claim made while reviewing this did not hold up: that the key's fingerprint in the log is cut off.
  Nothing in the log shows that, so I have not relied on it.

## What would answer the question

1. **Whether the `deploy` login was expected.** Is 198.51.100.9 a normal source for that account, and is
   that key an approved one? The account's owner can answer this, and it is the most important open
   question.
2. **The log from 03:14:50 to at least 03:20.** Your alert stayed open until 03:20. The excerpt stops
   while failures were still arriving, so about five minutes are missing.
3. **What `deploy` did after logging in.** Session, `sudo` and command records for that login.
4. **Why one line uses a different clock.** web01's time and logging settings, so that line's time can be
   trusted.
