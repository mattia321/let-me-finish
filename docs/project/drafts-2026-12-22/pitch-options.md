# Two pitches, one decision

Draft, 2026-12-22 (Claude Code for Mattia). **The decision belongs to Mattia and Lars.**

## A: our model
**Pitch:** Let Me Finish is a small detector that listens to the sound around a pause, so a voice assistant can wait
through a stuttering block and still reply when you are done.

| | |
|---|---|
| Claim we can defend today | On 1,118 pauses from training and validation speakers, a quick model separated block pauses from *candidate* turn endings better than Smart Turn: AUC 0.768 against 0.705, gain +0.064 [+0.032, +0.099]. A control that hears only the silence reached 0.610, so we cannot yet say why. |
| Evidence | [check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md) |
| What a sceptical judge attacks | 1. "Your control is above chance, so the model may read the recording." 2. "Your endings are guessed from speaker names." 3. "AUC is not fewer cut-offs." 4. "Against silence length alone, within one speaker or episode, the gain is unclear." |
| Honest answer | All four are true today. Nobody has listened to a pause. No cut-off rate or reply delay exists on a test set. |
| Must be true by Thu Dec 24 evening | Control explained and near chance. Endings checked by ear, picked by the same rule as blocks. Test set labelled, frozen, hashed, run once. At a 0.7 s median delay, fewer cut-offs than Smart Turn with the 95% interval of the gain above zero. A page that works, and a clip we may show. |

## B: benchmark and personal timer (Plan B)
**Pitch:** We measured how often a silence timer and an open turn detector end your turn during a block, and we are
building a timer that adapts to your own pauses.

| | |
|---|---|
| Claim we can defend today | In block-labelled clips, a 0.7 s timer ended the turn in 68.1% [64.2, 71.5] of pauses. Smart Turn, asked once at 0.2 s, did so in 15.1% [11.8, 19.1]. Smart Turn was **not** worse on blocks than on natural pauses (16.8%). |
| Evidence | [check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md) |
| What a sceptical judge attacks | 1. "Where is the AI you built?" 2. "Smart Turn already handles most of it." 3. "Two systems are not a benchmark of today's detectors." 4. "Are these pauses really blocks?" 5. "A personal timer needs history, and a new user has none." |
| Honest answer | 1. The personal timer is simple, and we say so. It does not exist yet. 2. Yes, mostly, compared with a timer. 3. We name the two we tested. 4. Unknown until the ear check. 5. A new user gets the default timer. |
| Must be true by Thu Dec 24 evening | Ear check done and reported. Test-speaker pauses hand-labelled and scored once. Reply delay on real endings measured, so systems are compared at equal speed. Personal timer built and tested, or removed from the pitch. A page and a clip. |

## Recommendation: prepare B as the default, keep A open until Wed Dec 23, 21:00
Check 2 passes the limit written in [the plan](../PLAN.md), so by the letter it is "go". We still advise not writing
the story around the model yet: the plan's own control is not met. B's numbers need no new model, and A can be added
on top of B without throwing work away.

**What would change this to A:** all three, on hand-checked pauses, with the same picking rule for both classes and
folds split by episode:
1. the 95% interval of the silence-only control includes 0.5, **and**
2. the 95% interval of "model minus Smart Turn" stays above zero, **and**
3. the ear check finds the "finished" pauses are mostly real endings (our proposed line: 70%; agree it before listening).

Then the Dec 24 test still decides. If A's test gain is not clear, ship B.

## Scores (our own estimate, not a judge's)
Assumes each version's Dec 24 list is met. Today both would score lower, above all on execution.

| Criterion | A | Why | B | Why |
|---|---|---|---|---|
| Real-world impact | 7 | Clear problem; no user voice yet. | 7 | Same problem; a measurement helps builders. |
| Technical and AI | 7 | Own head on frozen Whisper, strong checks, but simple. | 5 | Careful evaluation, little AI of our own. |
| Innovation | 7 | Stutter-aware endpointing; the architecture is not new. | 6 | Useful measurement; an adaptive timer is a modest idea. |
| Execution | 5 | Demo and test run are not built; most at risk. | 6 | Less to build. |
| Presentation | 7 | Strong before-and-after moment, limits to explain. | 7 | Plain story, but the second system already does fairly well. |
| **Mean** | **6.6** | | **6.2** | |
