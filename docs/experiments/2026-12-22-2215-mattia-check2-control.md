# Experiment (exploratory): why does check 2's silence-only control reach 0.610?

- **Date / author:** 2026-12-22 22:15, mattia (Claude Code)
- **Status:** all of this is exploratory, run after check 2. It does not change check 2's result or verdict
  (`2026-12-22-2210-mattia-check2-features.md`).
- **Data:** the same 1,118 train and dev pauses. No test speakers.

## Tests, listed before any of them was run
All use ROC AUC for block against finished, 95% intervals over speakers (2,000 resamples), logistic regression with the
folds, C grid and pipeline of check 2. Every result is reported.

1. **Simple numbers alone:** (a) loudness of the 0.2 s; (b) its spectrum, 8 log band energies relative to the total;
   (c) noise floor, 5th percentile of 20 ms frame loudness in the 8 s input; (d) show; (e) year, from the episode URL;
   (f) distance from the pause start to the nearest labelled clip edge; (g) position of the pause start inside its clip;
   (h) length of speech before the pause; and all together. Codec cannot be read: the source files were deleted.
   "Explains the control best" = the one whose strata (quintiles, or categories) leave the lowest control AUC when only
   pairs inside one stratum are compared. Rank correlation with the control's score is also given.
2. **Window:** the control on 0.0-0.2, 0.1-0.3 and 0.2-0.4 s of the pause, each as recorded and scaled to -30 dBFS,
   on pauses of at least 0.3 s (first two) and at least 0.4 s (all three).
3. **Folds by episode and speaker:** check 2's speaker folds, and training also drops every episode that occurs in the
   held-out fold. Model and control and a fitted silence length; Smart Turn and raw silence length are not trained.
4. **Matched pairs:** one block and one finished pause of the same show with noise floors within 1 dB, greedy in
   random order (seed 0), no reuse. Share of pairs ranked correctly, for model (check 2's scores), Smart Turn,
   silence length and control, and the model's gains.
5. **Does the model add to silence length:** regression on log silence length, against log silence length plus the
   model's score. The score for training rows comes from folds inside the training part only.
6. **Ear-check list:** 20 pauses per class, random (seed 0), not chosen by score.

## Results (exploratory)
- **Commit:** 2e60590 (list and code, before the run)   **Command:** `python -m lmf.check2_control`
- AUC, 95% intervals over speakers. Block 667, finished 451 unless said.

### 1. Simple numbers alone
"Control left" is the control's AUC (0.610 overall) when only pairs inside one stratum are compared.

| Numbers | Alone [95% CI] | Control left | Rank correlation with control |
|---|---|---|---|
| Loudness of the silence | 0.499 [0.439, 0.563] | 0.600 | +0.04 |
| Spectrum of the silence | 0.541 [0.480, 0.593] | 0.592 | +0.33 |
| Noise floor | 0.534 [0.466, 0.602] | 0.596 | +0.23 |
| Show | 0.604 [0.541, 0.675] | **0.567** | +0.24 |
| Year (missing for 343 pauses) | 0.554 [0.484, 0.621] | 0.589 | +0.21 |
| Distance from clip edge | 0.591 [0.551, 0.631] | 0.602 | +0.10 |
| Position in clip | 0.586 [0.550, 0.619] | 0.603 | +0.04 |
| Speech before the pause | 0.544 [0.498, 0.595] | 0.611 | +0.00 |
| All together | **0.693** [0.636, 0.750] | 0.567 | +0.30 |

Show is the single variable that explains most, and it explains only part. **All the simple numbers together reach
0.693 without listening to any speech**, about the level of Smart Turn (0.705). Clip edge and position come from how
we picked the pauses.

### 2. Window and loudness (control only)
| Window | At least 0.3 s (n=1,118) | scaled to -30 dBFS | At least 0.4 s (n=1,050) | scaled |
|---|---|---|---|---|
| 0.0-0.2 s | 0.610 [0.567, 0.651] | 0.553 [0.507, 0.597] | 0.611 [0.569, 0.654] | 0.532 [0.472, 0.591] |
| 0.1-0.3 s | 0.609 [0.560, 0.657] | 0.542 [0.479, 0.602] | 0.583 [0.534, 0.633] | 0.551 [0.496, 0.610] |
| 0.2-0.4 s | | | 0.583 [0.523, 0.639] | 0.544 [0.500, 0.585] |

Scaling the loudness removes roughly 40 to 70% of the excess over chance. A later window changes little, so a speech
tail or echo is not shown to be the cause. Loudness alone is at chance, so it is not simply "one class is louder".

### 3. Folds by episode and speaker
One fold keeps only 48% of its training pauses (a host's episodes), the others 94 to 99%.

| System | AUC | Model minus it |
|---|---|---|
| Model | 0.759 [0.703, 0.816] | |
| Control | 0.598 [0.555, 0.640] | +0.161 [+0.101, +0.221] |
| Smart Turn 0.2 s | 0.705 [0.652, 0.756] | +0.054 [+0.023, +0.090] |
| Silence length | 0.685 [0.645, 0.721] | +0.074 [+0.003, +0.146] |
| Silence length, fitted | 0.677 [0.636, 0.716] | +0.082 [+0.009, +0.155] |

Shared recordings between folds are not what drives the result.

### 4. Matched on show and noise floor (389 pairs)
| System | Pairs ranked correctly | Model minus it |
|---|---|---|
| Model | 0.779 [0.681, 0.870] | |
| Smart Turn 0.2 s | 0.710 [0.589, 0.801] | +0.069 [-0.008, +0.191] |
| Silence length | 0.668 [0.594, 0.760] | +0.111 [-0.014, +0.229] |
| Control | 0.573 [0.484, 0.639] | +0.206 [+0.099, +0.337] |

The gains keep their size, but **neither is clear any more**. Matching brings the control near chance.

### 5. Silence length plus the model
Silence length alone 0.681 [0.641, 0.718], with the model's score 0.783 [0.736, 0.822]: **+0.102** [+0.050, +0.152].
The model adds information that silence length does not have. That information need not be how the speech stopped.

### 6. Ear-check list
`interim/check2/earcheck40.csv` in the local data folder (not committed). `python -m lmf.listen check2` makes the
listening page from it (set `LMF_DATA` to the data folder first). Run on 2026-12-22: 40 clips, page at
`label/check2/index.html` in the data folder, no labels or scores in the page. Nobody has listened yet.

## May we say "the model hears how speech stopped"?
**Not yet.** The model beats the silence-only control by a wide margin in every test where the two are compared, and adds
to silence length, so it uses something in the audio before the pause. But that can also be who is talking, the kind of
conversation or how the pauses were picked: simple numbers alone already reach 0.693, the gain over Smart Turn is not
clear after matching, and no label has been checked by ear. **The settling test** (pass rule to be written first): on
pauses a person has confirmed as silent block or real ending, compared only within the same episode, with the silence in
the model's input replaced by digital zeros and loudness normalised, the model's gain over silence length and over
Smart Turn must have a 95% interval above zero.
