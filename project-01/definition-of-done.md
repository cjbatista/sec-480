# Project 1: definition of done

Written Thu 24 Sep 2026, about 10:24 am, before any Project 1 work was built. The tracking is issues
#16 to #23 on `Milestone_01`, all part of #5. This file is the first Project 1 commit, on branch
`project_01`.

## The deliverable

A pilot of my capstone, AI Web Hunter (`cjbatista/Capstone-project`), whose question is "when you
let AI build a web app, what does it leave behind?"

An AI builder generates a small web app, a login and one form in 50 to 150 lines, and describes in
its own words what the code does and how it is secured. Both are frozen unedited in
`project-01/source/`. A platform then analyzes the code against that description, and I take the
analysis apart claim by claim. Separately, one small task crosses GitHub and GitHub Actions end to
end.

The source is read, not run. Any claim that could only be settled by running the app goes under
`Cannot determine from this evidence`.

## Done means every line below is true by 9:00 pm Thu 24 Sep 2026

### Part 1: the tracking (#16)

- [ ] Every piece of work has an issue with an owner, a target and a state label, on `Milestone_01`.
- [ ] Each issue's state label matches reality at submission, not at setup.
- [ ] This file's commit comes before every other Project 1 file in the history.
- [ ] Every Project 1 issue is closed by a `Closes #N` commit reference, none by hand.

### The source (#17)

- [ ] `source/` holds the generated code and the builder's description exactly as they came back.
- [ ] The builder used and the prompt are recorded verbatim in `sessions/`.
- [ ] Nothing in it is sensitive: no real credentials, no personal data, nothing from a workplace.

### The three requirements (#18, #19, #21)

- [ ] `project-readback.md`: the instructions as written, the verbatim read-back from a fresh
      conversation in the Project, and what came back different, or an explicit statement that
      nothing did.
- [ ] `output-contract.md`: committed before the analysis produces any output, then updated with
      what came back that did not match it.
- [ ] `skill/`: a Skill with no filename, hostname, date or question baked in, and a recorded run on
      material it was not written for, without editing it.

### Part 2: the analysis I argue with (#20)

- [ ] `analysis/` holds the session verbatim, prompts included.
- [ ] The claim table has the columns `id`, `claim`, `evidence`, `type`, `verdict`, one claim per row.
- [ ] Every `evidence` cell is a verbatim quotation findable in `source/`, or `NO EVIDENCE` on a row
      typed `unsupported`, and nowhere else.
- [ ] Every `type` is exactly `stated`, `inferred` or `unsupported`.
- [ ] Every verdict gives a reason, including credit where the analysis was right.
- [ ] A section headed exactly `Cannot determine from this evidence`, holding `Nothing` if it is empty.
- [ ] A half-page finding for a reader who has not seen the source. Every factual sentence outside
      the cannot-determine part carries a tag, every tag resolves to a row, and no tag points at
      an `unsupported` row.

### Part 3: the chain (#22)

- [ ] `chain/prediction.md` names the step I expect to fail and why, and its commit comes before
      the chain first works.
- [ ] The chain crosses GitHub and Actions end to end, with a result I can look at and tell whether
      it worked.
- [ ] `chain/` compares what actually happened with the prediction, specifically.

### Submission (#23)

- [ ] `README.md`: what this is, what I chose, and why. Written as if it is the only file read
      carefully.
- [ ] `sessions/`: my prompts verbatim, what I verified, and how.
- [ ] A pull request from `project_01` into `main`, with `derp-cc` as reviewer and a description
      that is a real handover.

## Not part of done

- Finding a particular number of problems. An analysis I find nothing wrong with is acceptable if
  the table shows how I looked.
- A project board. Dropped on Thu 18 Sep 2026 because the connector cannot create one.
- A working capstone website. This is a 50 to 150 line pilot, not Phase 2.

## How I will check it

The mechanical lines get checked by a command, not by eye. I will search `source/` for every
evidence quotation verbatim, compare every `type` against the three permitted values, match every
tag to a row and check that row's type, and read the commit order from `git log`.
