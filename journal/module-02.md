# Technical journal: module 2

*Revised Wed 21 Oct 2026 after the unit 1 feedback, which said four of these five headings described what I did without saying what I made of it, and that heading 3 named changes that did not match my own change note. The first version is in the history at `2471c96`. Nothing else in module 2 has changed.*

## The process I wrote, and where it came from

The process makes the reviewer copy the question word for word before reading a line, quote a log line for every claim or write NO EVIDENCE, finish with what cannot be determined, check every successful login's account, source and method against the failures, and convert every timestamp to one zone first. Instructions 4 and 5 came out of the interview, and that is the part that surprised me: I already did both when I read a log, I had just never said so. Asked how I decide whether a successful login is part of an attack, I said the source has to match. Asked what I do first, I said put things in order and watch the time zones. Those were habits, not rules, until the interview made me write them down.

Somebody else using this process on anything other than an SSH auth log would have to change instructions 4 and 8. They name fields, account, source address, method, result, that this log has and a web server log does not. The other six would carry over as written.

## Where the platform was confidently wrong

The claim was that the key fingerprint on the accepted `deploy` login "appears cut off", because a full OpenSSH SHA256 fingerprint is 43 characters. It rested on nothing in the twenty lines. The log shows a fingerprint; it says nothing about how long one should be. The claim came from the platform's general knowledge, stated in the same voice as the things the log actually said.

I did not doubt it on my own. I found it because question 3 of the six asked whether anything in the log says the fingerprint is incomplete, and when I went to point at the line, there was no line. That is the honest answer and it is the useful one: a confident claim in the middle of correct claims read as correct to me, and what caught it was being made to find the evidence for each one separately. That is why instruction 7 now exists.

## What my own process missed, and what fixing it cost

Three things. I replaced instruction 1, because the analysis had quietly turned "Was the host compromised?" into "Does this log show the host was compromised?" and I only saw it by putting the two sentences side by side. I added instruction 6, because the analysis called an IP address "the attacker" throughout, and I had deliberately held that rule back after the interview as "maybe later". Later arrived in the first run. I added 7 for the fingerprint claim above, and 8 because every failed line said `invalid user`, which means those attempts could never have succeeded, and the analysis recorded the words without drawing the conclusion. I caught that one by hand; no instruction covered it.

None of these were there because I was doing them in my head, and a process that lives in my head is not a process anybody else can run. What they cost: every claim now carries a label and often an extra sentence, so a review is longer and slower to read whether or not anything is found; sentences read awkwardly, "203.0.113.44" instead of "the attacker"; and instruction 1 means the answer will sometimes have to say the real question cannot be answered from this log, which is not what the person who asked wants to hear.

## What I could not tell

Whether the host was compromised, which was the whole ticket. More specifically: line 12 is the only accepted login, a key login for `deploy`, and it carries a `+00:00` offset while every other line carries `-04:00`. Read one way it lands in the middle of the attack. Read the other way it is four hours later, which its process id supports. I wrote the finding as "cannot determine" and I still do not know which reading is right. I finished the module without being sure I had read that one line correctly, and everything about whether the login matters depends on it.

## The handover I received against the one I wrote

The note I was given said to skim for the successful login and start from there, that timestamps are in local time "I think", and that if it looks like a brute force it usually is. Each of those would have led me wrong on this log: starting from the success treats it as the attack's result, the timestamps are not all in one zone, and the brute force was real but against accounts that did not exist. Mine quotes a line for every claim and ends with what cannot be determined, so the next person can check it rather than trust it.

What I left out that they will need: the tool and the log references are not in the finding, so they need the critique and the log beside it, and the finding does not say how to rerun the review. The process is in `process.md`, but the finding does not point there. If I handed this to someone tomorrow, that pointer is the first thing they would ask for.
