## What it does

For a small shop owner, my project shows what happens to payment information when a customer enters it into an online store built by AI. The Builder creates the store using fake visitors, and the Security Reviewer reads the code to see how payment information is handled. The owner gets 8 PASS or FAIL results showing how the store performed against the security rules. It does not prove the store is SOC 2 compliant or that it is safe to accept real payments.

## What I built and what Claude built

**What I did or decided myself**

- I chose the topic of looking at how AI handles payment information in an online store.
- On December 4, I discussed changing the project scope with Joe, and he approved the new direction focused on fake payment information and what happens to it during checkout.
- I wrote the original prompt that tells the Builder AI to create the online store.
- I decided that the project would only use fake visitors and fake payment information, with no real customer data or purchases.
- I made decisions about what the project should and should not claim, especially that passing the rules does not mean the store is SOC 2 compliant.
- I reviewed Claude's work, gave approval for changes, and made decisions about what to keep.

**What Claude did**

- Built the fictional online store based on my prompt.
- Built the four AI roles: Builder, Security Reviewer, Checker, and Page Maker, based on the crew I chose.
- Created the role instructions and supporting Skills.
- Developed the eight security rules and the two code checks, along with the PASS/FAIL reporting system.
- Created the fake visitor data and supporting project files.
- Created and organized the GitHub issues and project structure.
- Made most of the code changes and handled the technical implementation.
- Created the results page showing the eight security verdicts.

The biggest distinction is that I came up with the project idea, made the scope decisions, wrote the original prompt, and approved the direction. Claude did most of the actual building, coding, and technical implementation. I don't want to take credit for work Claude performed.

## What failed

The two biggest issues I remember are the original topic change and the difference between what I expected the Builder to create and what my prompt actually asked for.

1. **Changing the original topic:** My first idea focused on a wishlist click feature, but on December 4, I discussed changing the direction with Joe, and he approved the new scope around payment information in an AI-built online store. This changed what the project focused on and required me to move away from the original idea.
2. **The Builder creating a checkout that was too secure:** My project scope described a poorly secured store, but the prompt I gave the Builder only asked it to create an online clothing store with a checkout page. I never specifically asked it to include security weaknesses, so it created a fairly secure checkout and seven of the eight rules passed. This taught me that the results depend heavily on how the AI is prompted and that the prompt needs to match what you actually want the project to demonstrate.

**What I learned:** AI projects need human oversight. In this project, the original checkout didn't give me many security failures to demonstrate, so a broken copy had to be made to show how a failed rule would appear. It showed me why you can't just assume the AI will produce the results you expect.

## What I would change

I would spend more time improving the website's overall design and user experience. One thing I would add is a section explaining what a shop owner should do when a rule fails. The page currently shows what failed and explains the result, but it doesn't give the owner specific guidance on how to fix the issue. I think adding that would make the results more useful for someone without a cybersecurity background.

## AI use

1. **Interview questions:** I answered 12 questions about what I wanted the project to do, what information it should look at, who would use it, and what each AI role should be responsible for. This helped establish the original project direction before I changed the scope.
2. **Checkout prompt:** I wrote the original prompt asking the Builder to create an online clothing store with a checkout page. I kept it simple because I wanted to see what an AI would build normally, without specifically telling it to make security mistakes.
3. **Scope card:** Claude helped draft and revise the scope card after I discussed the project change with Joe on December 4. I reviewed the wording and made decisions about what the project would actually cover. My CJ's Mind tool, which uses Claude Code, was used to open PR #94.
4. **AI crew and technical work:** I decided on the four roles: Builder, Security Reviewer, Checker, and Page Maker. Claude Code, through my CJ's Mind tool, helped build the crew files and Checker script in PR #93. Claude also designed and built the five Skills and two checks, which I reviewed and approved.
5. **Reviewing AI output:** I didn't always accept Claude's wording as written. I made corrections to the scope card and reviewed the interview answers to make sure they reflected my actual decisions. Claude also coached me through writing these five answers by asking questions and checking my responses against the repository. The final wording is mine, but the feedback and corrections came from Claude.

I started the scheduled run by hand at about 6:38 pm.
Claude produced the Scheduled run: commit, with status.md and scheduled-check-results.json.
Claude Code carried out the steps in run-prompt.md

**AI tools used:**

- **Claude Code:** Coding, repository changes, technical implementation, and work through CJ's Mind.
- **Claude in Cowork:** Project planning, reviewing work, and writing assistance.
