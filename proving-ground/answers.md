## What it does

For a small shop owner, my project shows what happens to payment information when a customer enters it into an online store built by AI. It uses fake payment information to test the checkout and gives the owner 8 PASS or FAIL results showing how safely that information is handled. It does not prove the store is SOC 2 compliant or that it is safe to accept real payments.

## What I built and what Claude built

**What I did or decided myself**

- I chose the topic of looking at how AI handles payment information in an online store.
- On December 4, I agreed to change the project scope to focus specifically on fake payment information and what happens to it during checkout.
- I wrote the original prompt that tells the Builder AI to create the online store.
- I decided that the project would only use fake visitors and fake payment information, with no real customer data or purchases.
- I made decisions about what the project should and should not claim, especially that passing the checks does not mean the store is SOC 2 compliant.
- I reviewed Claude's work, gave approval for changes, and made decisions about what to keep.

**What Claude did**

- Built the fictional online store based on my prompt.
- Created the four AI roles: Builder, Security Reviewer, Checker, and Page Maker.
- Created the Skills and instructions that control how each role works.
- Developed the eight security checks and the PASS/FAIL reporting system.
- Created the fake visitor data and supporting project files.
- Created and organized the GitHub issues and project structure.
- Made most of the code changes and handled the technical implementation.
- Created the results page showing the eight security verdicts.

The biggest distinction: I came up with the project idea, made the scope decisions, wrote the original prompt, and approved the direction. Claude did most of the actual building, coding, and technical implementation. I don't want to take credit for work Claude performed.

## What failed

The two biggest issues I remember are the original topic change and the Builder not creating the poorly secured checkout I expected.

1. **Changing the original topic:** My first idea focused on a wishlist click feature, but on December 4, I discussed changing the direction with Joe, and he approved the new scope around payment information in an AI-built online store. I had to move away from the original idea and focus on something that could better demonstrate security risks.

2. **The Builder creating a checkout that was too secure:** I wanted the Builder to create a checkout with some security weaknesses so the Security Reviewer could identify them. Instead, it created a fairly secure checkout, so only rule R3 failed. This taught me that AI doesn't always produce the behavior you expect, even when you give it instructions. It also showed me that the quality of the results depends heavily on how the AI is prompted.

**What I learned:** AI projects need human oversight. Having multiple AI roles doesn't guarantee the outcome you want, and you still need to review what they produce instead of assuming everything worked correctly.

## What I would change

I would spend more time improving the website's overall design and user experience. I would make the checkout page and the results page look more professional and easier to navigate, especially for a small business owner who may not understand cybersecurity. I think presenting the security results in a clearer, more polished way would make the project easier to understand and more useful.
