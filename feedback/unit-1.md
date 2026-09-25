# Unit 1 feedback

Your scores are in Canvas. If anything here does not match what you think you submitted, reply on the issue in GitHub and I will take another look.

## Modules 1 to 3

The unit project is graded separately and is not covered here.

### Module 1

**What stood out**

* Exceptional on act-by-act evidence, showing the work rather than describing it.

### Module 2

**What stood out**

* You caught the question being swapped. The ticket asked whether the host was compromised and the analysis answered whether this log shows it. In your words: "not the same question... Nothing flagged the change... I only noticed it by putting the two sentences side by side." You then rewrote your first instruction so it cannot happen again.
* Your act 1 names a rule you decided to hold back rather than add, and why. Declining to add a rule, with the reason, is harder than adding one.

**Where it fell short**

* Act 2: the prompt and response are saved verbatim and the run is reproducible. Nothing is written up that you caught while it was running.
* Journal: the heading on where the platform was wrong is specific and names the fingerprint claim. The other four describe what you did without saying what you made of it, and heading 3 refers to changes C, D and E, which do not match the numbered changes in your own change note.

### Module 3

**What stood out**

* You built the claim checker as a workflow and then ran a negative control against it: an altered quotation, an invalid type, and NO EVIDENCE on an inferred row all failed as they should, while the real quotation and a correct NO EVIDENCE passed. Almost nobody tests that their own checker can fail.
* Your chain write-up is the clearest reasoning in the class on why a green run is not a passing run. "Success" means the check ran, not that the table passed, and zero rows would look like a pass, which is why your report prints the row count and treats zero as a failure.
