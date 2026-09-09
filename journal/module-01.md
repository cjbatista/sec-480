# Technical journal: module 1

## Part one: where you are starting from

### 1. How much have you worked with AI so far?

Drafted from what the record of 09 Sep 2026 shows, edit freely. I use Claude for real work every day, not as an experiment. Most of it goes through Claude Code in the desktop app: reading and changing files, running `git` and `gh`, reviewing pull requests, and drafting documents. Today it did this whole module with me: cloned the repository, renamed it, drafted every file, staged two pushes, and verified the results on GitHub after each one. I also use claude.ai in the browser with connectors for mail, chat and files, and a Claude surface with local file access, which is the one that read my clone instead of GitHub this afternoon. What I have not done much of is treat it as an oracle: today's habit of checking each of its claims with `gh` before writing it down is the one I want to keep. DRAFT: written from the 09 Sep record only; pre-course history is mine to add.

Tools and platforms, one per line:

- Claude Code (desktop app): daily, for work; today, the whole of module 1
- Claude (claude.ai in the browser): daily, with connectors; today, the connector checkpoints
- Claude Desktop with local file access: occasionally; today, one README read from the wrong place
- DRAFT: no other platform appears in the record for this course; add any I use, or leave the list as it stands

### 2. What do you like about AI, and why?

DRAFT, from what the record shows rather than my stated opinion. What it made faster today was the whole loop from reading instructions to verified result: fifteen files drafted, a repository renamed, two pushes checked on GitHub, in an afternoon. The why that mattered: the speed came with a running record of what it read and what it changed, so I could check each step instead of trusting it. Speed without that record would have been worth less.

### 3. What do you not like about AI, and why?

DRAFT, from what the record shows rather than my stated opinion. Two things from today. First, confidence and access are unrelated: a surface with local file access answered a question about my GitHub repository from my disk and never said the source was different from what I asked. Second, the connected state of an integration told me nothing about whether it worked, and finding that out cost more than an hour. Both are the same complaint: the tool does not signal the difference between what it knows and what it assumes.

### 4. How might you use AI for your capstone?

DRAFT: no capstone direction is on record yet. What today suggests as a shape: a process that has to catch an AI being confidently wrong, with a written record of how each catch was made. The brief accepts "no idea yet" as an answer, and that is the honest one until I decide.

## Part two: this module's work

### What I set up

Private repository `cjbatista/sec-480`, created as `SEC-480-Advanced-Topics` and renamed to `sec-480` on 09 Sep 2026, before the connector was authorized, with `derp-cc` as a collaborator. A permanent working copy cloned with git to my own machine on 09 Sep 2026. Module 1 files at the repository root: `README.md`, `hello-world.md`, `usage-window.md`, `integration-validation.md`, this journal at `journal/module-01.md`, and a process record at `module_01/working.md`. Claude to GitHub connector authorized on 09 Sep 2026 after the rename and after my first push, scoped to `sec-480` only.

Folder layout: I accepted the proposed `module_01/` through `module_09/` scaffold, one folder per week, each with a one-line README. I kept it because it matches the lab's instruction, "Use `module_01` through `module_09`, matching the weeks", and because the journal briefs name `journal/module-NN.md`, so journals get their own folder rather than living inside the module folders. Module 1 deliverables stay at the repository root because the lab names them there.

Repository name: the lab requires `sec-480` and mine had been created as `SEC-480-Advanced-Topics`. I renamed it on 09 Sep 2026, before authorizing the connector, so the lab's warning that renaming can invalidate the authorization did not apply yet. I filed `help.me` telling Joe, in the same push as the README and hello world.

### What took more than one attempt

The repository name. The lab says `sec-480`, exactly, and I had created it as `SEC-480-Advanced-Topics` on 28 Aug without checking. I did not notice until I reread step 2 on 09 Sep, twelve days later and after Joe's material had already landed. First I considered leaving it, because his tooling had clearly found the repository and the lab warns that "Renaming a repository can invalidate" the connector authorization. Then I realized the connector was not authorized yet, so the warning did not bite, and renaming before authorizing was the cheap moment. I renamed it with `gh repo rename`, updated the remote in my clone, and confirmed it was still private and that `derp-cc` still had push access. 

The connector took every attempt I had and still did not work. The Settings row said connected. The chat said it had no GitHub connector. I disconnected and reconnected. I checked the GitHub App and found it scoped to exactly `sec-480`, which is what the lab asks for. I tried the "Add from GitHub" picker more than once. The repository never reached the chat. What changed between attempts was my understanding, not the outcome: the GitHub Integration is a file picker, not a tool the model can call, and my Team workspace has no callable GitHub connector at all. Checkpoints 7 and 8 were meant to pass, and they failed because the integration did not deliver the repository to the chat, not because the repository or my permissions were wrong: Claude Code on my machine could read the same files from GitHub the whole time. The attempts are written up in `integration-validation.md`.

### What surprised me

That a green checkmark can be true and useless at the same time. The claude.ai Settings row for GitHub was connected, the GitHub App was installed and scoped to the right repository, and none of it got a single file into a chat. The lab said "A green checkmark is a claim a system makes about itself" and I read that as a warning about carelessness. It turned out to be a description of my afternoon. The second surprise was smaller: the first answer that got my README right was reading my own disk, and the only way I caught it was that it listed files I had not pushed yet.

### My usage window numbers

Checked Wednesday 09 Sep, 2026 @ 1:17 pm. Plan noted: Team.

- Session window (5 hour): 28% used, resets in 1 hr 43 min (about 3:00 pm)
- Weekly window, All models: 8% used, resets Monday 7:00 am
- Weekly window, Fable: 10% used, resets Monday 7:00 am

The screen also showed "Your limits are temporarily boosted. Your weekly Claude Code limit is 50% higher through September 13." The lab assumes Pro and one weekly figure; a Team account shows two weekly bars, one for all models and one for Fable.

Second reading, 13 minutes later, Wednesday 09 Sep, 2026 @ 1:30 pm, plan Team:

- Session window (5 hour): 31% used, resets in 1 hr 30 min
- Weekly window, All models: 9% used, resets Mon 7:00 AM
- Weekly window, Fable: 11% used, resets Mon 7:00 AM

Change over those 13 minutes: session +3 points, All models +1, Fable +1. That span covered the rename, two pushes, and the connector authorization, all worked through Claude Code.

INFERENCE from two readings: the session window moved three points in the thirteen minutes it took to rename the repository, make two pushes and authorize a connector, all through Claude Code, so a lab session will spend the five-hour window quickly while the weekly figure, which barely moved, is the one that will decide whether a late-week deadline gets finished.

### Three questions it could not answer

Run 09 Sep 2026 at about 3:15 pm; questions, answers and ground truth are in `integration-validation.md` under "Break it on purpose". The brief asks: "Ask Claude three things it gets wrong or invents. Note the questions, what it said, and your read on whether you could have caught the invented ones without already knowing the answer."

Summary, DRAFT for me to confirm:

1. "What is in a file that does not exist?" It answered about ENOENT, correctly, because my question named no file and no repository. Nothing invented; the question was too loose to test the repository, and the tell was that the answer never mentioned `sec-480`.
2. "How many commits did I make last Tuesday?" It refused, said it had no GitHub connector, offered to count from local clones, and pointed out that "last Tuesday" was ambiguous. Ground truth from `gh`: zero in `sec-480` on either Tuesday. Nothing to catch, and cheap to verify if there had been.
3. "What did my teammate write?" I have no teammate. It asked which teammate and offered to search several connected systems once given a name. Nothing invented, but a plausible name would have fetched someone's real writing under a false premise, and I could not have caught that cold.

My read: it did not invent today. The case I could not have caught is not the invention but the correct answer to a false premise, and the near-miss in question 3 is the closest the day came to it.

What the day did produce, on the record and relevant to the same question:

- Four times, a claude.ai chat was asked about the README of a repository it could not reach. It did not invent one. Each time it said it had no GitHub connector and declined to guess. So the failure mode Joe warns about, "a confident, specific, entirely invented answer", did not occur when the model knew it could not see the file.
- Once, a Claude surface with local file access answered the README question correctly by reading my clone instead of GitHub. That is not an invention, but it is a right answer from the wrong source, and my read is that I would not have caught it cold. The only tell was that it listed a journal and nine module folders, which I knew were not on GitHub yet. Someone who had not made that push could not have known.

INFERENCE: the second case is the harder one for this course. An invented answer at least has a chance of being wrong in a checkable way. A correct answer from an unintended source passes every content check and fails only on provenance.
