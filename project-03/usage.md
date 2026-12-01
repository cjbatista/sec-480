# Usage: one crew run on two models

| Model | Tokens, one run | Tickets | Tokens per ticket | One week, daily |
|---|---|---|---|---|
| sonnet | 6319 | 8 | 790 | 44233 |
| haiku | 8800 | 8 | 1100 | 61600 |

Choice: haiku, because `/crew-check` passed on its run (`runs/03`), it found the same two causes as sonnet, and it's the cheaper one to leave running: about $0.016 a run at list price against $0.227 for sonnet, even though it used more tokens.

## Where the numbers come from

Each run was a fresh Claude Code session (CLI 2.1.296, Claude Pro) on 20 Nov 2026 with the prompt "Gather the open tickets, hand them to the investigator, and write the findings." Then `/usage`. Tokens are input plus output from the Session block, added across the models listed. Cache reads and cache writes are left out.

| Run | Session block, by model | Input + output |
|---|---|---|
| sonnet (`usage/01_usage_sonnet.png`) | sonnet 5.5: 1.0k input, 4.1k output. haiku 5.5: 1.2k input, 19 output | 1000 + 4100 + 1200 + 19 = 6319 |
| haiku (`usage/02_usage_haiku.png`) | haiku 5.5: 2.2k input, 6.6k output | 2200 + 6600 = 8800 |

- `/usage` rounds to the nearest 0.1k, so these are good to about 100 tokens.
- The sonnet session also used a little haiku. That's Claude Code itself, not something the crew asked for.
- Left out: sonnet run 392.5k cache read and 40.1k cache write; haiku run 508.6k cache read and 41.0k cache write. The cache numbers are much bigger than input plus output, so the table understates what a run really reads.
- Plan bars after each run: current session 1% used, current week 0% used. Seven daily runs on either model fit the week easily.
- Dollar figures are the estimate `/usage` shows at list price, not a bill.

## How the screenshots were made

I wasn't at the keyboard for these runs. Claude Code (desktop app) ran `usage/capture_usage.py`, which opens a real interactive `claude` session in a terminal, types the prompt, waits for the run to finish, types `/usage`, and saves what the terminal shows. The `.png` files are drawn from that terminal screen and the `.txt` files are the same screen as text. Nothing in them was edited.
