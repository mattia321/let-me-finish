# Experiment: ear check of 50 "block" pauses

- **Date / author:** 2026-12-24 17:43, mattia (Claude Code)
- **Question:** how many of the pauses we call "block" are blocks, and what do the baselines do on those?
- **Commit:** 0c80849   **Command:** `python -m lmf.earcheck <person.csv> <ai.csv> <final.csv>` (`PYTHONPATH=src`, `LMF_DATA` set)
- **Data:** 50 block candidates from official train and dev speakers (30 speakers, at most 5 pauses each). No test speaker.
- **Who labelled:** Astra 6.3 (an AI) gave all 50 a first label. Mattia rated the 16 it was least sure of; those answers
  count there. Mattia listened to the other 34 and agreed with the AI's label, **seeing it, so not blind**.

## Results
| Label | Pauses |
|---|---|
| Silent block | 13 (26%) |
| Audible block | 15 (30%) |
| Natural pause | 15 (30%) |
| Real ending | 7 (14%) |

**28 of 50 (56%) are blocks.** Share of pauses each baseline would end, exact 95% intervals (they ignore that some
speakers appear more than once, so they are a little too narrow):

| Pauses | 0.7 s timer | Smart Turn, asked once at 0.2 s | Smart Turn, asked repeatedly |
|---|---|---|---|
| All blocks (28, 18 speakers) | 20 = 71% [51, 87] | 2 = 7% [1, 24] | 3 = 11% [2, 28] |
| Silent blocks (13) | 9 = 69% [39, 91] | 0 [0, 25] | 0 [0, 25] |
| Not a block (22) | 14 = 64% [41, 83] | 5 = 23% [8, 45] | 6 = 27% [11, 50] |
| Real endings only (7) | 6 = 86% [42, 100] | 4 = 57% [18, 90] | 5 = 71% [29, 96] |

**Person against AI, on the 16 hardest pauses only:** same label 4 of 16 (kappa -0.01); block or not 11 of 16 (kappa 0.38).
In all 5 disagreements on block or not, the person heard a block and the AI did not. Where both heard a block (8), they
agreed on silent or audible in 2.

## What it means
- Check 1 (`2026-12-22-1044-mattia-check1-baselines.md`) overstated Smart Turn's errors on blocks: part of its 15.1% comes
  from real endings, which it is right to call finished.
- Plan limit for check 1: "Smart Turn calls at least 15% of block pauses finished", otherwise Plan B. On confirmed blocks it
  is **7% (once) or 11% (repeatedly), below the limit both ways**. With 28 blocks, 15% or more is not ruled out.
- The timer still ends most blocks.
- Check 2 used the same unchecked block labels, so its numbers carry the same error.

## Failure cases / caveats
- Small. One person, and 34 labels confirmed after seeing the AI's answer.
- Silent against audible is not a reliable distinction here. The headline metric rests on it: report all blocks next to it.
- The AI's labels alone are not good enough for the test set.

## Artifacts
`interim/earcheck_my_ratings.csv`, `interim/astra_earcheck_labels_ai_only.csv`, `interim/astra_earcheck_labels.csv` (final) in the
local data folder (not committed).
