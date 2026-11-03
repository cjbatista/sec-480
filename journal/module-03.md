# Technical journal: module 3

## Planning first, and whether it helped

Knowing the five acts ahead of time did change how I worked. It made me think more about the order of the work and what evidence I would need to produce at each stage, instead of just completing tasks one at a time. Having the issues already tracked also gave me a clearer checklist to work against, especially when moving from the investigation into the final finding.

## The second system

Yes, it authorized, but validating it in both directions meant checking the actual behavior rather than relying on what the settings appeared to say. I tested the connection from both sides and verified that the expected request and response happened. If I had trusted the settings screen alone, I could have missed whether the authorization actually worked in practice, or whether the configuration only looked correct without the underlying connection behaving as expected.

## The prediction, and what actually happened

I picked step 2 because the whole chain depended on the GitHub Actions trigger actually starting when the request was pushed. I was reasoning that branch or path filters, or the workflow and request arriving in the same push, could prevent the trigger from firing. I focused on that dependency as the most likely failure point, but the actual failure was the push itself, which had a temporary server error and succeeded on retry. The prediction was wrong, but the reasoning was based on where I thought the chain was most dependent on GitHub behavior.

## The crossing point inside the chain

The crossing point was the push from GitHub into the GitHub Actions workflow. The request file was pushed to `module_03`, which triggered the workflow, and the workflow then read the request and evidence and wrote the report back into the repository. The report and bot commit showed that the step had actually run. If the trigger had done nothing, there would have been no Actions run or report commit to inspect, which would have made the failure visible at that crossing point.

## The claim I found hardest to type

C3 was the one I found hardest to classify, because the time window was inferred by combining two separate log entries rather than being directly stated in one place. I treated it as inferred because the evidence gave the last confirmed access before the gap and the first PATH_NOT_FOUND result after it, so the window follows from those two facts. I did not treat the exact deletion time as stated, because the logs never directly record it.

## What could not be determined, and how that felt

A little uncomfortable, because I wanted a definite answer, but the evidence just wasn't there. Saying "cannot determine" felt more honest than guessing.

## Where the platform was confident and wrong

C24 stood out, because the platform claimed those were svc-archive's first logged actions since CHG-2198, but the evidence only covered one day. The critique caught that the claim went beyond what the available logs could actually prove.

## The handover I wrote

Yes, it made me focus more on being clear about the uncertainties instead of just presenting the finding. I made sure the PR description called out what I was unsure about and what Joe should look at most closely, especially the evidence gaps around who actually deleted the folder.
