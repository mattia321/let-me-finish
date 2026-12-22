# Two pitches, one decision

Draft, 2026-12-22 (Claude Code for Mattia). **The decision belongs to Mattia and Lars.**

## The prior work both versions must name
- **[Lea et al., 2023](https://arxiv.org/pdf/2302.09044) (Apple)** already tuned an endpointer for people who stutter.
  Utterances cut off went from 23.8% at 450 ms median delay to 4.9% at 1,670 ms, 2.5% at 2,190 ms and 0.8% at
  3,100 ms (mean per participant; 41 people with moderate or severe stuttering). The fix exists. Its price is delay.
- **[Musthafa and Mahapatra, 2025](https://par.nsf.gov/servlets/purl/10666387)** discuss these errors and propose
  adaptive endpointing. **Our personal timer is not a new idea.**

Our numbers cannot be set beside theirs: other speech, other systems, other measures.

## A: our model
**Pitch:** Apple showed that tuning for stuttering works, at the price of a longer wait; we are testing whether a small
model on public data can cut off fewer blocks while the wait stays short.

**Difference to Lea et al.:** our aim, not yet measured, is fewer cut-offs at a short delay (0.7 s median), tested on
public data with code others can rerun, against an open turn detector.

| | |
|---|---|
| Claim we can defend today | The model's score adds to silence length: AUC 0.681 to 0.783, gain +0.102 [+0.050, +0.152]. It beats the silence-only control in every comparison. These are exploratory tests, no label has been checked by ear, and what the model uses is not known. |
| Evidence | [check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md) (result and verdict unchanged), [control tests](../../experiments/2026-12-22-2215-mattia-check2-control.md) |
| What a sceptical judge attacks | 1. "Apple already solved this." 2. "Simple numbers such as show, clip position and noise reach 0.693 without using the speech." 3. "Match on show and noise floor, and your gain over Smart Turn (+0.069) and over silence length (+0.111) has an interval that includes zero." 4. "Your endings are guessed from speaker names." 5. "AUC is not fewer cut-offs." |
| Honest answer | 1. They reduced cut-offs by waiting longer; we have not shown we can do better. 2 to 5 are true. |
| Must be true by Thu Dec 24 evening | Settling test (below) passed. Endings checked by ear, picked by the same rule as blocks. Test set labelled, frozen, hashed, run once. At a 0.7 s median delay, fewer cut-offs than Smart Turn with the 95% interval of the gain above zero. A page that works, and a clip we may show. |

## B: a measurement others can rerun (Plan B)
**Pitch:** We measure, on public stuttered speech and with code you can rerun, how often a silence timer and an open
turn detector end your turn during a block.

We also tested our own model result, and we publish what weakened it.

**Difference to Lea et al.:** they measured and tuned an endpointer in their own study; we measure an open detector
anyone can download, on public data. This difference is real but narrow, and it holds only if a stranger can rebuild
our numbers. B offers no better trade between cut-offs and delay.

The personal timer is now an extra baseline, not part of the pitch.

| | |
|---|---|
| Claim we can defend today | In block-labelled clips, a 0.7 s timer ended the turn in 68.1% [64.2, 71.5] of pauses. Smart Turn, asked once at 0.2 s, did so in 15.1% [11.8, 19.1]. Smart Turn was **not** worse on blocks than on natural pauses (16.8%). |
| Evidence | [check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md) |
| What a sceptical judge attacks | 1. "Apple measured this in 2023, with real users." 2. "Where is the AI you built?" 3. "Smart Turn already handles most of it." 4. "Two systems are not a benchmark." 5. "Adaptive endpointing has been proposed before." 6. "Are these pauses really blocks?" |
| Honest answer | 1. Yes. Ours covers an open detector, and you can check it. 2. Very little. 3. Yes, mostly, compared with a timer. 4. We name the two we tested. 5. Yes, and we cite it. 6. Unknown until the ear check. |
| Must be true by Thu Dec 24 evening | Ear check done and reported. Test-speaker pauses hand-labelled and scored once. Reply delay on real endings measured, so systems are compared at equal speed. A clean clone rebuilds the numbers. A page and a clip. |

## Recommendation: B, more firmly than before
**The evidence now supports A less.** The [control tests](../../experiments/2026-12-22-2215-mattia-check2-control.md) (exploratory) show that the model adds something
to silence length, but not that it hears how speech stopped. That something could be who is talking, the kind of
conversation or how the pauses were picked. After matching on show and noise floor, neither gain is clear. Check 2
still passes the limit in [the plan](../PLAN.md); its verdict is unchanged.

Prepare B. Keep A open only until Wed Dec 23, 21:00, for one test, with its pass rule written before it runs:

- only pauses a person has confirmed as silent block or real ending, compared within the same episode,
- the silence in the model's input replaced by digital zeros, loudness normalised,
- the model's gain over silence length **and** over Smart Turn has a 95% interval above zero.

If it fails, has too few confirmed pauses or does not run in time, ship B. It replaces our earlier condition on the
control alone, which was too easy: matching already brings the control near chance while both gains become unclear.
If it passes, the Dec 24 test still decides.

## Scores (our own estimate, not a judge's)
Assumes each version's Dec 24 list is met. Today both would score lower, above all on execution. Innovation is lowered
for the prior work: A from 7 to 6, B from 6 to 4. The control tests do not move the scores, because these assume
success. They make A's success less likely, so its higher mean is not a reason to pick it.

| Criterion | A | Why | B | Why |
|---|---|---|---|---|
| Real-world impact | 7 | Clear problem; no user voice yet. | 7 | Same problem; a measurement helps builders. |
| Technical and AI | 7 | Own head on frozen Whisper, simple; needs the settling test. | 5 | Careful evaluation, little AI of our own. |
| Innovation | 6 | Tuning for stuttering exists; a short-delay gain would add to it. | 4 | Measured and adaptive approaches exist; the open rerun is what is ours. |
| Execution | 5 | Demo and test run are not built; most at risk. | 6 | Less to build. |
| Presentation | 7 | Strong before-and-after moment, limits to explain. | 7 | Plain, honest story. |
| **Mean** | **6.4** | | **5.8** | |
