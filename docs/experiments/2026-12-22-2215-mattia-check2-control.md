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
