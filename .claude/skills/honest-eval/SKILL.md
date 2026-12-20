---
name: honest-eval
description: Rules and checklist for training and evaluating the Let Me Finish model so the results are credible to judges - frozen test set, baselines, matched-delay metric, confidence intervals, experiment files. Use before any training, evaluation or number that might go into the README.
---

# Honest evaluation

## Before the first run
- Test set: ~300 real pauses from held-out SEP-28k speakers, labelled with one written rule ("would a listener
  reasonably reply now?"), **frozen before any tuning**. Record its SHA-256 in a decision file. Only its owner edits it.
- Splits are speaker-exclusive (SEP-28k-Extended). No speaker appears in both train and test.
- Tune only on validation data. Look at the test set once, at the end.

## Every evaluation reports
- Baselines next to ours: Silero VAD + fixed timeout swept 0.3-3 s, and Smart Turn.
- Headline: cut-off rate on blocks **at the same median response delay** as the baseline, plus the full
  cut-off vs. delay curve.
- Bootstrap 95% confidence intervals (resample pauses, or speakers when possible), and n.
- Failure cases: listen to the worst 10 and write what they have in common.

## Write it down
One file per run in `docs/experiments/` from the template: question, commit, exact command, data split, test-set
hash, results table, caveats. README numbers come only from these files.

## Red flags (stop and tell your human)
- A big gain that appears only after changing the test set or the labelling rule.
- Our model beats the baseline only at one hand-picked threshold.
- Results on synthetic data are presented as results on real stuttering.
