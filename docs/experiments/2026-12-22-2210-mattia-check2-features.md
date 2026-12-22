# Experiment: check 2, Whisper-tiny features against silence length and Smart Turn

- **Date / author:** 2026-12-22 22:10, mattia (Claude Code)
- **Question:** does a logistic regression on frozen Whisper-tiny features separate block pauses from turn endings better
  than Smart Turn (the limit in PLAN.md section 4) and than silence length alone (OVERVIEW.md, day 1 test)?
- **Commit:** 851e8e1 (result), fbcaa1f (exploratory)   **Commands:** `python -m lmf.check2`, then
  `python -m lmf.check2_explore` (`PYTHONPATH=src`, `LMF_DATA` and `HF_HOME` set; CPU, 4 threads, about 15 min)
- **Data:** official SEP28k-E train and dev speakers only; no test speaker scored. 10-fold cross-validation split by
  speaker (not the separate validation split of the plan).

| Class | Pauses | Speakers | dev / train | Median length | Largest speaker share |
|---|---|---|---|---|---|
| Block | 667 | 93 | 607 / 60 | 0.93 s | 4.5% |
| Finished (candidates) | 451 | 63 | 397 / 54 | 1.31 s | 6.7% |

104 speakers in total. Dropped before the cap: 8 pauses in both classes; 159 block and 153 finished pauses whose 8 s of
input touched a test speaker's clip.

- **Model and settings:** fixed before the first result, listed at the top of `src/lmf/check2.py`. Input: the last 8 s up
  to 0.2 s into the silence. One model per fold, L2 logistic regression, C chosen inside the training folds.
- **Finished = our own rule, not the plan's diarization** (it needs a pyannote token): neighbouring SEP-28k clips with
  different speakers, and the pause within 1 s of the boundary.

## Results
ROC AUC, block against finished (0.5 = chance), 95% intervals resampling speakers, same 1,118 pauses.

| System | AUC [95% CI] | Model minus this system |
|---|---|---|
| **Model** (Whisper-tiny + logistic regression, 0.2 s) | **0.768** [0.714, 0.821] | |
| Smart Turn v3.2, asked at 0.2 s | 0.705 [0.652, 0.756] | **+0.064** [+0.032, +0.099] |
| Silence length (whole pause, what a timer sees) | 0.685 [0.645, 0.721] | +0.083 [+0.013, +0.153] |
| Smart Turn, highest score at 0.2 to 2.5 s (secondary) | 0.715 [0.669, 0.759] | +0.053 [+0.020, +0.091] |
| Control: hears only the 0.2 s of silence | 0.610 [0.568, 0.650] | +0.158 [+0.101, +0.218] (exploratory) |

Smart Turn scores were computed again for these pauses (same code as check 1).

**Verdict by the plan's limit** ("The quick model separates block from ending better than Smart Turn, and the 95%
interval of the gain is above zero"): **pass**. It also beats silence length on these pauses.

**But the plan's control is not met.** It "must be close to chance" and is at 0.610. Part of what separates the two
classes is in the silence itself (room noise, recording, or how the two kinds of pause were picked), and the model can
use it. Do not quote the 0.768 as "hears how speech stopped" until this is explained.

## Exploratory (run after seeing the result)
Only block / finished pairs from the same speaker or the same episode are compared.

| System | Same speaker (52, 6,411 pairs) | Same episode (53, 5,419 pairs) |
|---|---|---|
| Model | 0.749 | 0.723 |
| Smart Turn 0.2 s | 0.690 | 0.661 |
| Silence length | 0.696 | 0.698 |
| Control | 0.595 | 0.575 |
| Model minus Smart Turn | +0.060 [+0.008, +0.126] | +0.062 [+0.003, +0.135] |
| Model minus silence length | +0.054 [-0.024, +0.122] | +0.025 [-0.058, +0.104] |

The gain over Smart Turn stays, barely. **The gain over silence length is not clear any more.** The control stays above
chance, so speaker or episode identity does not explain all of it.

## Failure cases / caveats
- **Nobody has listened.** Many "block pauses" may be breaths, and many "finished" pauses may be wrong: speaker names are
  per 3 s clip and come from automatic clustering, so the change may not be at the pause.
- The two classes are picked by different rules (overlap with a labelled clip; nearness to a clip boundary).
- Folds are split by speaker, not by episode, so one recording can be on both sides of a fold.
- Silence length is the finished length of the pause; the model and Smart Turn decide at 0.2 s. A real assistant has
  no more than the timer.
- AUC only. No cut-off rate or reply delay, so nothing here says users would be cut off less often.
- Highest "finished" scores on blocks (show/episode at seconds): WomenWhoStutter/6 at 1491.2 (0.94), StutterTalk/62 at
  342.5 (0.90), WomenWhoStutter/93 at 1987.5 (0.89). Lowest on endings: WomenWhoStutter/6 at 526.3 (0.05),
  StutterTalk/68 at 527.6 (0.10), WomenWhoStutter/0 at 2325.1 (0.13). Not listened to.

## Artifacts
`interim/check2/scores.csv` and `features.npz` in the local data folder (not committed).
