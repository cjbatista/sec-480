# Technical journal, module 6: directing the work

## 1. My repository, seen as a stranger would see it

The thing that stands out most is the bare README. Nothing surprised me, because that one line, my name and the course and nothing else, is exactly what I asked Claude to do. It makes sense to me because I know how I set everything up, but I can see a stranger landing on it and being confused, because it points nowhere. The cool part is seeing something I directed into existence. The scary part is knowing I never typed it out myself. That is the weirdest part of the whole thing.

## 2. The plan that turned out to be wrong

Honestly, I didn't think about the difference between `main` and the branch when I made the plan. I was focused on getting the README finished and making sure it worked, not on where it lived. I didn't fully consider that the work stays on the branch until the PR is merged. Being wrong about it taught me that finishing something on a branch doesn't make it part of the main repo. If the plan had just worked, I would never have looked at how branches and merges actually move work onto `main`. Now I know to watch that, not just the finished product.

## 3. Criteria written before any output existed

Writing the criteria before starting was harder than I expected. I had a general idea of what I wanted the README to look like, but writing down what actually counted as finished made me think about details I hadn't considered. I didn't realize how much things like where the work lived and how someone else would find it mattered until I had to put them into the criteria. The clearest case was that I had no label for module 1, which sits on `main` but never had its own pull request, so I had to settle on calling it "merged" and explain it under the table. Having an idea of what I want and actually defining what success looks like turned out to be two different things.

## 4. The intervention I nearly did not make

Honestly, I almost let it slide because what the worker wrote sounded right and I had no reason to question it at first. I probably would have trusted it if I hadn't been checking everything against my criteria. After running the commands I saw it wasn't fully accurate: four of module 1's commits went straight to `main`, but the last one came through PR #10, so the history needed correcting. I would check it again every time. It showed me that AI giving an answer that looks correct doesn't make it accurate, and I need to verify the work instead of just trusting what it gives me.

## 5. What a log with no interventions in it would mean

I think it's a bit of both, but probably more that I directed the work well. I had a clear idea of what I wanted Claude to do, so there weren't many moments where I needed to step in. At the same time, I could have watched more closely. The branch slip, switching the clone to `module_05` and back while the worker was still running, showed me that even small things I do while the AI is working can cause problems. Everything turning out fine doesn't mean I handled the process perfectly. I need to stay more involved and actually pay attention instead of assuming it's all going smoothly.

## 6. The criterion that was wrong

I focused too much on making sure the README showed the correct pull request status at the moment it was created, instead of whether that status would stay accurate. Seeing #24 and #34 still listed as open after I'd merged them showed me the problem. What I should have asked for was something that checks and updates the statuses over time, like having the morning status job write them, instead of just getting everything right once. I learned that something can be technically correct when it's made and still go out of date quickly.
