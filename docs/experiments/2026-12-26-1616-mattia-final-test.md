# Experiment: the final test (AI-rated)

- **Date / author:** 2026-12-26 16:16, mattia (Claude Code)
- **Question:** how often do a silence timer and Smart Turn v3.2 end the turn during a stuttering block, and at what waiting time?
- **Commits:** 0b0a1e1 (final test, run once), 383889b (equal delay)
- **Commands:** `python -m lmf.final_test score astra_test_labels.csv "AI (Astra 6.3; names itself OpenAI Codex, GPT-6)"`,
  then `python -m lmf.equal_delay <result folder>` (`PYTHONPATH=src`, `LMF_DATA` set)
- **Data:** frozen test split, 300 pauses from 83 speakers never used before; 2 unusable, 298 scored. Label file SHA-256
  `52b24c1bd658f33bec41eaa15b84126d6d6c846a3b4113ce2b37b76d1b16340f`, frozen before scoring.
- **Rule:** `docs/decisions/2026-12-26-1201-mattia-scoring-rule.md`. **All labels come from an AI. No person has rated a test pause for us.**

## Main result
| | Blocks ended (123 blocks, 55 speakers) | Mean wait after a real ending |
|---|---|---|
| Timer, 0.7 s | 74 = 60% [49%, 70%] | 0.70 s |
| Smart Turn, as shipped | 12 = 10% [5%, 16%] | 1.33 s (57 AI-labelled endings) or 1.66 s (778 detected endings) |

1. **Against the 0.7 s timer, Smart Turn ends far fewer blocks:** 50 points fewer [39, 60].
2. **Against a timer that waits equally long, no advantage is shown.** +7 points [-2, +17] at 1.33 s, 0 points [-9, +9] at 1.66 s.
   So we cannot say that Smart Turn as shipped does better than simply waiting longer.

## Planned table
| System | Mean delay after an ending | All blocks ended | Silent blocks ended | Natural pauses ended |
|---|---|---|---|---|
| Timer 0.3 s | 0.30 s | 123/123 = 100% [97%, 100%] | 59/59 = 100% [94%, 100%] | 118/118 = 100% [97%, 100%] |
| Timer 0.5 s | 0.50 s | 98/123 = 80% [70%, 88%] | 51/59 = 86% [75%, 94%] | 92/118 = 78% [69%, 85%] |
| Timer 0.7 s | 0.70 s | 74/123 = 60% [49%, 70%] | 44/59 = 75% [62%, 85%] | 70/118 = 59% [49%, 69%] |
| Timer 1.0 s | 1.00 s | 33/123 = 27% [19%, 36%] | 22/59 = 37% [25%, 51%] | 28/118 = 24% [16%, 33%] |
| Timer 1.5 s | 1.50 s | 14/123 = 11% [4%, 20%] | 10/59 = 17% [5%, 32%] | 10/118 = 8% [4%, 15%] |
| Timer 2.0 s | 2.00 s | 10/123 = 8% [1%, 16%] | 8/59 = 14% [2%, 28%] | 3/118 = 3% [0%, 7%] |
| Timer 3.0 s | 3.00 s | 2/123 = 2% [0%, 6%] | 0/59 = 0% [0%, 6%] | 0/118 = 0% [0%, 3%] |
| Timer 5.0 s | 5.00 s | 1/123 = 1% [0%, 4%] | 0/59 = 0% [0%, 6%] | 0/118 = 0% [0%, 3%] |
| Smart Turn, then 1.0 s | 0.52 s | 41/123 = 33% [25%, 42%] | 24/59 = 41% [28%, 54%] | 40/118 = 34% [25%, 43%] |
| Smart Turn, then 1.5 s | 0.72 s | 24/123 = 20% [12%, 28%] | 12/59 = 20% [8%, 35%] | 25/118 = 21% [14%, 30%] |
| Smart Turn, then 2.0 s | 0.93 s | 20/123 = 16% [8%, 24%] | 10/59 = 17% [5%, 31%] | 18/118 = 15% [9%, 23%] |
| Smart Turn, then 3.0 s (as shipped) | 1.33 s | 12/123 = 10% [5%, 16%] | 2/59 = 3% [0%, 12%] | 16/118 = 14% [8%, 21%] |
| Smart Turn, then 5.0 s | 2.14 s | 11/123 = 9% [4%, 15%] | 2/59 = 3% [0%, 12%] | 16/118 = 14% [8%, 21%] |

Smart Turn recognises the ending at 0.2 s: 34/57 = 60% [44%, 75%]. Otherwise the reply comes after 3.0 s.
Smart Turn asked repeatedly (no time limit), all blocks ended: 17/123 = 14% [8%, 21%].
0.7 s timer: 74/123 = 60% [49%, 70%]; minus Smart Turn as shipped: +50 points [+39, +60].
timer with the same mean delay (1.33 s): 21/123 = 17% [10%, 26%]; minus Smart Turn as shipped: +7 points [-2, +17].

The equal-delay interval does not include the uncertainty of the delay itself, which rests on 57 endings. Delays assume that nobody else speaks while the system waits.

## Equal waiting time
Only the 3 s rows were planned. The others were compared **after** the result was known.

| Smart Turn limit | Delay from | Mean delay | Smart Turn ends | Timer with that delay ends | Timer minus Smart Turn |
|---|---|---|---|---|---|
| 3.0 s | 57 labelled endings | 1.33 s | 12/123 = 10% [5%, 16%] | 21/123 = 17% [10%, 26%] | +7 points [-2, +17] |
| 3.0 s | 778 detected endings | 1.66 s | 12/123 = 10% [5%, 16%] | 12/123 = 10% [3%, 18%] | +0 points [-9, +9] |
| 2.0 s | 57 labelled endings | 0.93 s | 20/123 = 16% [8%, 24%] | 40/123 = 33% [24%, 42%] | +16 points [+8, +24] |
| 2.0 s | 778 detected endings | 1.14 s | 20/123 = 16% [8%, 24%] | 28/123 = 23% [15%, 31%] | +7 points [+0, +13] |
| 1.5 s | 57 labelled endings | 0.72 s | 24/123 = 20% [12%, 28%] | 72/123 = 59% [48%, 68%] | +39 points [+30, +48] |
| 1.5 s | 778 detected endings | 0.88 s | 24/123 = 20% [12%, 28%] | 42/123 = 34% [26%, 43%] | +15 points [+7, +22] |
| 1.0 s | 57 labelled endings | 0.52 s | 41/123 = 33% [25%, 42%] | 96/123 = 78% [69%, 86%] | +45 points [+34, +56] |
| 1.0 s | 778 detected endings | 0.62 s | 41/123 = 33% [25%, 42%] | 80/123 = 65% [54%, 74%] | +32 points [+21, +43] |

**Observation, not a tested claim:** with a shorter limit (1 to 2 s), Smart Turn ended fewer blocks than an equally slow timer, with
both delay estimates. Its judgement seems to help when a system must answer fast; the 3 s limit uses up that benefit. This needs a new test.

## Rough human cross-check
`python -m lmf.annotator_check <result folder>`, made after the result was known. Three people annotated each 3 s clip of the dataset, not
the pause itself.

| Annotators who heard a block in the clip | Pauses | Labelled as a block |
|---|---|---|
| 0 of 3 | 81 | 20 = 25% |
| 1 of 3 | 48 | 9 = 19% |
| 2 of 3 | 140 | 71 = 51% |
| 3 of 3 | 29 | 23 = 79% |

Blocks that at least 2 annotators heard too: timer 0.7 s 56/94 = 60% [46%, 71%], Smart Turn as shipped 11/94 = 12% [6%, 20%], timer at the same mean delay (1.33 s) 16/94 = 17% [9%, 26%], difference +5 points [-5, +16].

The AI's labels follow what people heard, but not closely. The result is the same on the blocks where both agree.

## What it does not show
- **The labels are not checked by people.** In the ear check the AI missed 5 of 13 blocks among the hardest pauses. A block that it calls
  an ending disappears from the block count and also changes the delay.
- **Blocks were not cut off more often than natural pauses:** timer 60% against 59%, Smart Turn 10% against 14%. The problem we measure
  is pauses in the speech of people who stutter, not an effect of blocks alone.
- The rehearsal on 28 ear-check blocks looked better for Smart Turn at equal delay (+29 points, only 7 endings). The larger test did not
  confirm that.
- Podcast speech, and only pauses of at least 0.3 s in clips where the dataset's annotators marked a block or a natural pause.
