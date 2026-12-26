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
We developed a benchmark workflow and a preliminary comparison of two endpointing policies on stuttered
speech: a fixed silence timer and Pipecat's open Smart Turn v3.2 detector.
Our synchronised browser demo lets a viewer compare the same clip and see
when each policy would end the turn. It replays supplied endpoint outputs;
it does not run live inference. The built-in demonstration is illustrative.

## How we built it
Silero VAD finds candidate pauses in SEP-28k podcast speech. Our planned final
protocol holds out speakers, caps candidates per speaker, randomises clips and
collects human labels and, if needed, a separate AI-rated fallback without seeing detector scores. Labels
must be frozen before scoring. The team plans to use human ratings as the primary
result if at least 150 are available; otherwise report the primary result explicitly
as AI-rated, with any human subset and agreement separately. The protocol sweeps silence timeouts from
0.3–5 seconds. Smart Turn is asked once at 0.2 s into silence, ends if P(finished) > 0.5,
and otherwise ends after 3 s of silence (varied 1–5 s for the curve). We measure
block cut-offs and mean delay after a real ending; the mean captures missed endings. Completion of this final
run remains unverified.
Credit [SEP-28k](https://arxiv.org/abs/2102.12394) and
[Smart Turn](https://huggingface.co/pipecat-ai/smart-turn-v3).
No custom trained model is submitted.

## What we learned so far
In a preliminary train/dev ear check of 50 candidates (30 speakers), 28 were
judged blocks. A 0.7 s timer ended 20/28 (71%); Smart Turn ended 2/28 (7%)
when asked once and 3/28 (11%) when polled repeatedly. One listener reviewed
AI-assisted labels, 34 non-blind. This was neither a held-out measurement nor
a matched-delay comparison, and these are fractions of block pauses, not all
requests. [Experiment notes](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-24-1743-mattia-ear-check.md).

We tried our own classifier with frozen speech features, but control experiments
did not establish that it distinguished blocks reliably for the intended reason.
Instead of claiming an improvement, we followed our predefined fallback to
measure the existing open detector.

We have not verified a final frozen-test result. The exploratory comparison
above therefore motivates further evaluation; it does not establish a general
or matched-delay performance advantage. AI ratings missed 5 of 13 blocks among
the hardest exploratory pauses; AI-rated results are not human ground truth.

A separate, automatically detected speaker-change analysis found 778 candidate
endings across 78 podcast episodes. Smart Turn recognised 372/778 (48%,
95% episode-resampled interval 44–52%) at 0.2 s. With the 3 s fallback, the
calculated mean wait was 1.66 s, assuming nobody else speaks during the wait.
These endings were not checked by human listeners; speaker changes can include
interruptions. This is a secondary latency estimate, not the final labelled
block benchmark or a matched-delay performance claim.
[Experiment](https://github.com/mattia321/let-me-finish/blob/mattia/pause-finder/docs/experiments/2026-12-26-1342-mattia-reply-delay.md).

## Limitations
Podcast pauses differ from short voice commands. Not all stuttering blocks
are silent or detectable by VAD; block versus natural pause and audible versus
silent can be ambiguous. Results describe the policies and samples tested,
not every commercial voice assistant. We need wider consented evaluation and
integration into real speech interfaces.

## Credits and reproducibility
The [fixed scoring rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md) records the model file and SHA-256 before the final test.
Source: [browser replay](https://github.com/mattia321/let-me-finish/tree/lars/web-demo/demo) and
[Smart Turn wrapper and pause extraction](https://github.com/mattia321/let-me-finish/tree/main/src/lmf).
The [demo README](README.md) describes how to run the UI and the limitations
of reproducing the exploratory results without private inputs. Demo:
`python -m http.server 8000 --directory demo`. Credit both teammates and AI
assistance. Do not commit raw voices, private labels, model weights or secrets.

## Internal release checklist (not Devpost copy)
- [ ] If final test results become available, replace the unverified-result paragraph with actual counts, coverage/agreement, speaker-level 95% intervals, all/silent block cut-offs and genuine-ending delays. Only claim matched delay if supported. Record the frozen label hash, scoring rule (including no decision), experiment commit/command, dataset terms and actual model artifact revision/hash.
- [ ] Public demo video ≤3 minutes; permission-cleared clip or owned simulated recording labelled as such.
- [ ] Judge-accessible source and README linking both the demo and actual inference code. Either publish with team approval or grant the organizer approved private access under the official requirements; no raw audio/data/secrets.
- [ ] If hosted, test logged-out initial page and audio playback; imports do not survive reload.
- [ ] Review final copy, both team members, credits and [requirements](https://forgehacks-december-2026.devpost.com/#requirements) together before submitting.

Team target: 26 Dec 20:00 CET. Official deadline: 27 Dec 18:00 CET.
