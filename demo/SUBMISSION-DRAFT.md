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
We built a reproducible benchmark of two endpointing policies on stuttered
speech: a fixed silence timer and Pipecat's open Smart Turn v3.2 detector.
Our synchronised browser demo lets a viewer compare the same clip and see
when each policy would end the turn. It replays supplied endpoint outputs;
it does not run live inference. The built-in demonstration is illustrative.

## How we built it
Silero VAD finds candidate pauses in SEP-28k podcast speech. We hold out
speakers, cap the number of candidates per speaker, randomise the clips, and
ask human listeners to label pauses without seeing detector scores. We freeze
the labels before scoring. The evaluation sweeps silence timeouts from
0.3–5 seconds and runs Smart Turn with a predefined reply rule, reporting the
fraction of blocks cut off and response delay on genuine endings.
Credit [SEP-28k](https://arxiv.org/abs/2102.12394) and
[Smart Turn](https://huggingface.co/pipecat-ai/smart-turn-v3).
No custom trained model is submitted.

## What we learned so far
In a preliminary train/dev ear check of 50 candidates (30 speakers), 28 were
judged blocks. A 0.7 s timer ended 20/28 (71%); Smart Turn ended 2/28 (7%)
when asked once and 3/28 (11%) when polled repeatedly. One listener reviewed
AI-assisted labels, 34 non-blind. This was neither a held-out measurement nor
a matched-delay comparison, and these are fractions of block pauses, not all
requests. [Experiment notes](https://github.com/mattia321/let-me-finish/blob/mattia/pause-finder/docs/experiments/2026-12-24-1743-mattia-ear-check.md).

We tried our own classifier with frozen speech features, but control experiments
did not establish that it distinguished blocks reliably for the intended reason.
Instead of claiming an improvement, we followed our predefined fallback to
measure the existing open detector.

[FINAL RESULT: insert actual frozen-test counts, labeler coverage/agreement,
speaker-level intervals, cut-offs on all and silent blocks, and delay on true
endings. Only claim equal-delay comparison if the measured operating points
support it. If no final result, explicitly say so and disclose partial coverage.]

## Limitations
Podcast pauses differ from short voice commands. Not all stuttering blocks
are silent or detectable by VAD; block versus natural pause and audible versus
silent can be ambiguous. Results describe the policies and samples tested,
not every commercial voice assistant. We need wider consented evaluation and
integration into real speech interfaces.

## Credits and reproducibility
List dataset terms, model licence and exact model artifact revision/hash,
evaluation commit/command, frozen label hash, scoring rule and actual label
coverage. Credit both teammates and AI assistance. Do not commit raw voices,
private labels, model weights or secrets. Demo: `python -m http.server 8000 --directory demo`.

## Internal release checklist (not Devpost copy)
- [ ] Confirm final results, frozen label hash, scoring rule (including no decision), and model artifact revision/hash.
- [ ] Public demo video ≤3 minutes; permission-cleared clip or owned simulated recording labelled as such.
- [ ] Judge-accessible source and reproducible README; no raw audio/data/secrets.
- [ ] If hosted, test logged-out initial page and audio playback; imports do not survive reload.
- [ ] Review final copy, both team members, credits and [requirements](https://forgehacks-december-2026.devpost.com/#requirements) together before submitting.

Team target: 26 Dec 20:00 CET. Official deadline: 27 Dec 18:00 CET.
