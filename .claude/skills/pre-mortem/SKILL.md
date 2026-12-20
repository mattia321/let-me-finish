---
name: pre-mortem
description: Hard pre-mortem of a plan, idea or result by an independent strong model - fatal flaws, claims to verify, the one change that most raises the chance of winning. Use before committing to a direction (data choice, demo plan, fallback switch) and before the final README.
---

# Pre-mortem

On Dec 19 an Opus pre-mortem found problems that three scoring judges missed (for example: SEP-28k labels are
per 3 s clip with no block timestamps; many blocks are not silent). Scores tell you *how good*; a pre-mortem tells
you *what will break*.

## How
1. Write the plan or result to a file (what, data, model, evaluation, demo, remaining days).
2. Brief (system prompt): "You are a senior ML researcher and veteran hackathon judge doing a hard pre-mortem. You do
   not know who wrote this. Be blunt and specific. JSON only."
3. Ask for: `fatal_flaws`, `claims_to_verify` (datasets, licenses, published numbers), `how_to_win` (one change),
   `execution_risk` (low/medium/high), and a go / change / stop verdict.
4. Run with `python tools/headless.py --model opus ...` (or fable). Add `--read-dir docs` if it should read our files.
5. Put each claim to verify into STATUS as a task, and each accepted change into a decision file.

## Rule
Verify claims against the primary source (paper, dataset page, license file), not against another model's answer.
