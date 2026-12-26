# Decision: version B, the benchmark

- **Date / author:** 2026-12-24 17:47, mattia (Claude Code)
- **Agreed by:** Mattia; Lars to confirm
- **Status:** proposed until Lars confirms

## Context
The ear check (`docs/experiments/2026-12-24-1743-mattia-ear-check.md`) found that 28 of 50 "block" pauses are blocks. On those,
Smart Turn ends 2 (asked once) or 3 (asked repeatedly), a 0.7 s timer 20. PLAN.md section 4 says: below 15%, Plan B.

## Options
1. **A, our own model.** Smart Turn leaves little to improve, and check 2 could not show that our model hears how speech
   stopped (branch `mattia/check2`).
2. **B, the benchmark.** How often do a silence timer and an open turn detector end the turn during a stuttering block?

## Decision and why
**B.** It follows the limit we set before the data. Message, if the test set confirms it: *simple timers cut off most
blocks; an open turn detector cuts off far fewer.* If it does not, we report what we find.

## Consequences
- **No trained model is submitted.** Check 2 is reported as a negative result. The personal timer is an optional extra.
- **Test set:** 300 candidate pauses from 83 test speakers, random order, at most 15 per speaker (set before any label or
  score, because two speakers supplied 26% without it). Id list, sorted, one per line, SHA-256:
  `a2f8d7ef61229b9cf65730b9a88a54ef5f0f5bb27e1c5a70e696570d34d1c11b`
- **Labels come from people only.** The AI missed 5 of 13 blocks among the hardest ear-check pauses. Lars labels all,
  Mattia the first 60 separately, both without model scores. The label file's hash goes into a decision file before scoring.
- **Measured once, after that:** timer swept 0.3 to 5 s, and Smart Turn. Cut-off rate on all blocks and on silent blocks
  (people agree poorly on silent or audible, so both are shown), reply delay on real endings, 95% intervals over speakers.
- **Smart Turn's reply rule** is written down before scoring, including what happens when it never says "finished".

| When (CET) | What | Who |
|---|---|---|
| Fri Dec 25, 18:00 | 300 labels, or as many as done | Lars |
| Fri Dec 25, 18:00 | Same first 60; scoring rule written; demo audio chosen | Mattia |
| Fri Dec 25, evening | Hash the labels, run the test once | Mattia |
| Sat Dec 26, 14:00 | README and numbers; page and video with real results | Mattia; Lars |
| Sat Dec 26, 20:00 | Submitted | both |
