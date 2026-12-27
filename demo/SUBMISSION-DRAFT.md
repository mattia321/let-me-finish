# Submission copy — Version B draft, not for publishing yet

## Name and tagline
Let Me Finish — Measuring when voice systems stop listening during stuttering blocks.
ForgeHacks December 2026 · AI for Social Good · Mattia and Lars.

## Inspiration
For people who stutter, a pause can be part of a sentence rather than the end
of a turn. Fixed silence timers can interrupt just when a speaker needs time.
[Lea et al. (2023)](https://arxiv.org/abs/2302.09044) studied this problem in
speech recognition. We want teams building voice interfaces to measure the
trade-off between interruptions and waiting.

## What it does
We developed a benchmark workflow and a held-out comparison of two endpointing policies on stuttered
speech: a fixed silence timer and Pipecat's open Smart Turn v3.2 detector.
Our synchronised browser demo lets a viewer compare the same clip and see
when each policy would end the turn. It replays supplied endpoint outputs;
it does not run live inference. The built-in demonstration is illustrative.

## How we built it
Silero VAD finds candidate pauses in SEP-28k podcast speech. We hold out
speakers and freeze labels before scoring. An AI rated 300 pauses without
seeing detector scores or dataset labels. Two independent copies of the same
model agreed on 258/300 (86%); this is consistency, not human validation.
No person rated a test pause for us in this run. The test sweeps silence timers
from 0.3–5 seconds. Smart Turn is asked once at 0.2 s into silence, ends if
P(finished) > 0.5, and otherwise ends after 3 s (varied 1–5 s for the curve).
We measure cut-offs and mean wait on AI-labelled real endings. The fixed
rule and frozen hash are linked below. Credit [SEP-28k](https://arxiv.org/abs/2102.12394)
and [Smart Turn](https://huggingface.co/pipecat-ai/smart-turn-v3).
No custom trained model is submitted.

## What we learned
**AI-rated final test:** 300 held-out pauses from 83 speakers; 298 scored
and 2 unusable. Among 123 AI-rated blocks (55 speakers):

| Policy | Mean wait | Blocks ended (95% CI) |
|---|---:|---|
| 0.7 s timer | 0.70 s | 74/123, 60% [49, 70] |
| Smart Turn as shipped | 1.33 s | 12/123, 10% [5, 16] |
| Timer at same wait | 1.33 s | 21/123, 17% [10, 26] |

Smart Turn ends fewer blocks than the 0.7 s timer, but waits longer.
At equal wait the difference is 7 percentage points [−2, +17], so we
found **no clear advantage**. The mean delay uses 57 AI-labelled endings.
A second estimate on 778 automatically detected candidate endings from
78 episodes yields 1.66 s: both policies end 10% of AI-rated blocks at
that mean wait (difference 0 points [−9, +9]). Speaker changes can be
interruptions; these endings are not human-checked. The equal-delay
intervals omit uncertainty in the delay estimate.

Silent blocks: 44/59 (75%) for the 0.7 s timer vs 2/59 (3%) for Smart Turn.
Natural pauses were cut off about as often as blocks: 59% and 14%,
respectively. This measures pauses in the speech of people who stutter,
not preferential treatment of blocks or all voice assistant requests.
[Final experiment, counts, curves and intervals](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-26-1616-mattia-final-test.md).

Our own speech-feature classifier did not establish a reliable improvement
under the control experiment. Instead, we followed our predefined fallback:
build a test that reveals the interruption-versus-wait trade-off.
Shorter Smart Turn limits are a promising exploratory observation, not a
confirmed improvement. More human-validated testing is needed.

## Limitations
The exploratory ear check found AI missed 5 of 13 hard blocks; AI labels are not human ground truth. Podcast pauses differ from short voice commands. Not all stuttering blocks
are silent or detectable by VAD; block versus natural pause and audible versus
silent can be ambiguous. Results describe the policies and samples tested,
not every commercial voice assistant. We need wider consented evaluation and
integration into real speech interfaces.

## Credits and reproducibility
The [frozen label decision](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1614-mattia-ai-labels-frozen.md) records SHA-256 `52b24c1bd658f33bec41eaa15b84126d6d6c846a3b4113ce2b37b76d1b16340f`.
The [fixed scoring rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md) records the model file and SHA-256 before the final test.
Source: [browser replay](https://github.com/mattia321/let-me-finish/tree/lars/web-demo/demo) and
[Smart Turn wrapper and pause extraction](https://github.com/mattia321/let-me-finish/tree/main/src/lmf).
The [demo README](README.md) describes how to run the UI and the limitations
of reproducing the frozen-test results without private inputs. Demo:
`python -m http.server 8000 --directory demo`. Credit both teammates and AI
assistance. Do not commit raw voices, private labels, model weights or secrets.

## Internal release checklist (not Devpost copy)
- [x] Final AI-rated aggregates, coverage, uncertainty, matched-delay caveat and frozen label hash integrated; sources linked. Later human labels require separate verified scores.
- [ ] Public demo video ≤3 minutes; permission-cleared clip or owned simulated recording labelled as such.
- [ ] Judge-accessible source and README linking both the demo and actual inference code. Either publish with team approval or grant the organizer approved private access under the official requirements; no raw audio/data/secrets.
- [ ] If hosted, test logged-out initial page and audio playback; imports do not survive reload.
- [ ] Review final copy, both team members, credits and [requirements](https://forgehacks-december-2026.devpost.com/#requirements) together before submitting.

Team target: 26 Dec 20:00 CET. Official deadline: 27 Dec 18:00 CET.
