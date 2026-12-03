Topic: Checking whether the code Claude writes for one clothing-store product-page click feature is safe, so a small shop owner with no security background can tell if they can trust it
Input: A prompt I write asking for one product-page click feature for a made-up clothing store, so no real shop or customer data is involved.
Output: One demo clothing-store product page that shows its own pass/fail safety-check results, written for a small shop owner, and states that passing a few checks inspired by SOC 2 doesn't prove the code is safe or SOC 2 compliant.
Crew: Builder (writes the click feature from my prompt), Security Reviewer (reads that code for risky patterns), Checker (runs the pass/fail checks and stops the run on a FAIL), Page Maker (builds the demo page showing the results).
Not doing: Checkout and payment processing. The project looks only at the product-page click feature and never touches carts, payment forms or customer data.
