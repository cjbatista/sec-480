<h3 align="center">SEC 480: Advanced AI Practicum</h3>

# S03 Survey: after Unit 3

**Not graded. Not evaluated for correctness. There is no answer here that counts against you.**

This is the third of these. It gets compared against your own answers in the first two rather
than against anyone else's, so the only thing any of it can measure is your own movement.

An honest rating is worth more to you than a generous one. A rating that has gone **down** since
the last survey is a real and common result: Unit 3 put several agents between you and the
answer, and spent a week making you prove a handoff did what it said. Seeing how a crew can fail
quietly is what makes the same skill feel less solid than it did. That is progress wearing an
unflattering number.

## How to complete it

Copy this file into your repository as `surveys/S03.md` and fill it in there. Due
**Thursday 19 November, 9:00 pm**, with Project 3.

Complete it **after you finish Project 3**, not before.

Answer in one sitting, and do not look anything up first. The rating is about what you can do
right now without checking.

Every question is either a number from 1 to 5 or a pick from a list. Nothing here needs a
paragraph.

## The scale

**1 is low, 5 is high.** This measures **efficacy**, what you can actually accomplish, not how
efficient you are at it. Slow and correct is a high rating.

**Rating** | **Means**
-----------|----------
1 | I have not worked with this
2 | I have followed instructions in it, but could not do it unaided
3 | I can do routine work in it unaided, and I know when I am stuck
4 | I can handle unfamiliar problems in it and usually work them out
5 | I could teach it, and I know where my own knowledge runs out

## Part 1: this unit's material

Same scale.

**Area** | **Rating**
---------|----------
Telling chat apart from an agent working on the files (module 7) | 
Checking a claim against the evidence with bash before believing it (module 7) | 
Saying where the state lives at each step of a piece of AI work (module 7) | 
Planning a crew of agents before building one (module 7) | 
Writing a CLAUDE.md, a skill, a subagent and a hook for real work (module 8) | 
Cleaning data with Python before an agent sees it (module 8) | 
Building a handoff between two agents that carries a receipt (module 8) | 
Noticing when a handoff dropped something, and finding out why (module 8) | 
Keeping a password, or any sensitive data, out of everything a model sees (module 9) | 
Writing a test that fails when the work is broken, not just one that passes (module 9) | 
Measuring how many tokens AI work uses, from my own usage, on two models (Project 3) | 
Packaging my checks as a Claude Code plugin with one command (Project 3) | 
Drawing a crew as a Mermaid diagram (module 8) | 
Keeping a status page true to the files behind it (Project 3) | 
Putting a crew on a schedule, with rules for what it must never do (Project 3) | 

## Part 2: the unit's actual claim

Unit 3 said this repeatedly: **with several agents, the failure to watch for is the handoff
that did nothing, while every agent reports success.**

1. **How true did that turn out to be for you?** 1 is not at all, 5 is completely.

   Rating: 

2. **Which of these comes closest to your experience of it?** Pick one.

   * It held. Something was dropped between agents and nothing complained
   * It half held. Something was dropped, but one of the agents did complain
   * It did not hold. My failures were inside one agent, not between them
   * I did not have enough go wrong to say

3. **When your nothing-dropped check passed, what did you take that to mean?** Pick the closest.

   * That the work was right
   * That nothing was dropped, and nothing more
   * Nothing, until I had seen it fail on a broken copy
   * I did not get a test working

## Part 3: Unit 3 itself

This part is about the course, not about you. 1 is not at all, 5 is completely.

**Statement** | **Rating**
--------------|----------
The pre-session material prepared me for what we did | 
I knew what I was supposed to produce | 
The pace worked for me | 
I can see why this unit mattered | 
The unit built on Unit 2 rather than starting over | 
Having one storyline across the unit helped me keep track | 

Then pick one answer for each of the following.

**1. Which was the most useful?**
Module 7 / Module 8 / Module 9 / Project 3

**2. Which was the least useful, or the most confusing?**
Module 7 / Module 8 / Module 9 / Project 3

**3. In module 9 you broke a copy of your own findings, and the checker broke one too. How did
that land?** Pick the closest.

* It worked. I trust a test differently now
* It worked, but only after the checker's broken copy caught something mine did not
* It felt like a trick, but I see the point
* It felt like a trick and I am not sure what I got from it
* My check never ran, so it did not land

**4. Project 3 ran your crew on a schedule. Which is closest?**

* It ran the first time, and status.md matched the run
* It ran, but status.md's numbers were wrong and I had to fix the prompt
* /crew-check said FAIL and the run stopped, as I told it to
* It never ran on schedule, and I said so in my note

**5. AI was a tool on every piece of this unit. Which is closest to how you used it?**

* It wrote most of the work, and I directed and checked
* We split it, roughly evenly
* I wrote most of it and used AI for parts
* I used it less than I expected to

## Part 4: usage

1. **Did you hit a daily or weekly usage limit during this unit?** Pick one.

   * No
   * Yes, once
   * Yes, more than once
   * Not sure

2. **If you hit a limit, what were you doing?** Pick the closest.

   * Not applicable, I did not hit one
   * Building the crew in module 8
   * Writing or debugging the checks in module 9
   * Running the crew for Project 3, by hand
   * Scheduled runs for Project 3
   * Something else

3. **Could you measure your crew's tokens per ticket in Project 3?** Pick one.

   * Yes, from my own usage
   * Roughly
   * No

## Part 5: one sentence

**What is one thing you would want a crew of agents to prove to you before you let it run
unattended?**

A sentence is enough. If the answer is "nothing", write "nothing", and that is a real answer.
