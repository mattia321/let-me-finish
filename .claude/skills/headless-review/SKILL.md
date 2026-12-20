---
name: headless-review
description: Get an independent review, check or scoring from a fresh isolated Claude worker that has not seen this chat (claude -p --safe-mode). Use for reviewing code or a write-up, checking claims, bulk classification or labelling help, instead of an in-chat subagent.
---

# Headless review

A headless worker starts in an empty folder with `--safe-mode`: no CLAUDE.md, memory, hooks, skills or MCP and no
view of your chat. It costs a few thousand tokens of context instead of ~50k for an in-chat subagent, and because
it has not seen your reasoning, it will not simply agree with you.

## How
1. Write the brief to a file: exactly which files, the question, the output format (JSON if a script reads it).
   Briefs go on stdin; Windows caps command lines near 32k characters.
2. Run: `python tools/headless.py --model sonnet --system sys.md --prompt brief.md --read-dir src --out review.md`
   - `--read-dir` lets it read (never write) that folder. Without it, paste the content into the brief.
3. Read the answer yourself before acting on it. It is a second opinion, not an order.

## Which model
- `haiku`: bulk labelling, classification, simple checks.
- `sonnet`: code review, rewriting to a template.
- `opus` or `fable`: hard judgment (design, evaluation validity, pre-mortems), visual review.

## Rules
- At most ~4 workers in parallel; run long jobs in the background.
- Cache results by a hash of model + prompt when you call it in a loop (see tools/judge_panel.py pattern).
- Never put secrets, personal recordings or private people's data in a brief.
- `total_cost_usd` in the output is a list-price figure, not a charge on a subscription login; it still uses quota.
- Needs `claude` on PATH and `claude auth login` done once on the machine.
