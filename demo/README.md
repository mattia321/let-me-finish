# Let Me Finish — browser demo

Run from a clean checkout:

    python -m http.server 8000 --directory demo

Open http://localhost:8000. No npm, server API, microphone, credentials, or network
dependency. The default preview is a **scripted illustration**, not measured
model output. Version B compares a fixed silence timer with open Pipecat Smart
Turn v3.2; Let Me Finish is the benchmark, not a new trained model. No private audio or test data are bundled. This is suitable for
viewing the final AI-rated aggregate and testing the UI.

## Judge source entry point

The browser replay is on this branch. The benchmark implementation, scoring
rule, and project README are now on [main](https://github.com/mattia321/let-me-finish/tree/main)
(merged PRs #3 and #4). Use these source entry points until the team's demo PR is merged:

- [Browser demo and tests](https://github.com/mattia321/let-me-finish/tree/lars/web-demo/demo).
- [Benchmark source](https://github.com/mattia321/let-me-finish/tree/main/src/lmf),
  [scoring rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md)
  and [final experiment](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-26-1616-mattia-final-test.md).

From a clean clone (repository access required):

    git clone --branch lars/web-demo https://github.com/mattia321/let-me-finish.git
    cd let-me-finish
    python -m http.server 8000 --directory demo

The benchmark implementation in main can run both policies on a team-owned or
permission-cleared recording. It needs Python 3.11+, ffmpeg and the dependencies
in main's `requirements.txt`. From a separate checkout of main, set
`PYTHONPATH=src` and `LMF_DATA` to a directory outside the repo. Leave 4 s of
quiet at the end of a recording. For example:

    python -m lmf.demo_clip recording.wav

This prints the actual speech intervals and endpoint decisions. To export an
example JSON and WAV for the UI, supply an output path, label, and one transcript
string per detected speech interval, as documented in `src/lmf/demo_clip.py`.
Use the label "Simulated pause, recorded by a team member. Example chosen to illustrate."
only for an actual team-made simulated recording. No audio is committed.

The exploratory experiment names commit `0c80849` and the command
`python -m lmf.earcheck <person.csv> <ai.csv> <final.csv>`. Its private inputs
are excluded. Final scoring is implemented in main as
`python -m lmf.final_test score <labels.csv> <rating-source>`, which was run once after the AI labels were frozen. See the final experiment for the actual command and commits.

The official [requirements](https://forgehacks-december-2026.devpost.com/#requirements)
allow a private repository shared with the designated organizer as an alternative
to public source. Verify judge access and entry points before submission; do not
change repository visibility or grant access without team approval.

## Evaluation integration

On every page load, the demo reads `demo-results.json` from the same directory.
The bundled file is the exact final aggregate JSON from
[Mattia's run](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-26-1616-mattia-final-test.json),
with `ratingSource: "ai-rated"`. Manual imports override the bundle and hide
the run-specific summary cards. Old JSON without that field is marked "Rating
source unspecified"; do not use it as the submission default. Serve using HTTP.

The decision allowed human ratings as the primary result if at least 150
arrived. At the final AI run, no human had rated a test pause for us. Any
subsequent human subset must be frozen and scored separately; show agreement
and provenance, never silently mix sources.

After the test set is frozen and the final run is complete, the evaluator can
supply an authorised clip's precomputed output through **Load evaluated clip**.
JSON format (example uses invented timestamps strictly to document the schema):

    {
      "title": "Example clip",
      "duration": 5,
      "speech": [{"start":0,"end":1.1,"text":"Set a timer for t—"},
                 {"start":2.6,"end":3.7,"text":"ten minutes."}],
      "fixedDecision": 1.8,
      "fixedOutcome": "cut",
      "adaptiveDecision": 4.2,
      "adaptiveOutcome": "done",
      "reply": "Timer set for ten minutes.",
      "provenance": "Illustrative example; not a measured result",
      "scores": [{"time":1.3,"probability":0.12},{"time":4.2,"probability":0.8}]
    }

Times are seconds relative to the clip. `speech` is sorted, non-overlapping.
Decisions must be actual emitted times from each endpointing policy, or null
with outcome "no decision". Outcome values are "cut", "done", or "no decision".
`adaptiveDecision` and `adaptiveOutcome` refer to Smart Turn; the field names remain for import compatibility. Optional scores are chronological Smart Turn P(finished) values. The `reply` is illustrative only; imported clips show endpoint events, not fabricated assistant replies. The UI does not infer
these values or train any model. It displays only supplied outputs. The default
preview has no fabricated probability curve. Attach authorised local audio
matching the clip length; it stays on the device, never uploaded. The same audio
and playhead drive both views. Text updates at the start of annotated intervals;
it is a display transcript, not ASR.

For **Load evaluator results**, use evaluator-produced JSON:

    {
      "split": "held-out",
      "ratingSource": "human-rated",
      "source": "Experiment path, commit, test set hash and speaker-resampling method",
      "series": [
        {"name":"Fixed timer","points":[{"delay":0.7,"rate":0.5,"low":0.4,"high":0.6}]},
        {"name":"Smart Turn v3.2","points":[{"delay":0.7,"rate":0.3,"low":0.2,"high":0.4}]}
      ],
      "headline": {"system":"Smart Turn v3.2","delay":0.7,"rate":0.3,"detail":"Illustrative only"}
    }

The values above are schema examples, **not experimental results**. Delay is
mean delay after a real ending in seconds; rate, low and high are proportions (0–1).
Require a source, real speaker-held-out comparison, and 95% confidence intervals
before publishing. Confirm the actual rating source before setting `ratingSource`. The optional headline must match a curve point. No held-out
data, weights, names, or voices should be committed. Export only approved
aggregate statistics and explicitly permitted demo material.

The fixed final-test rule asks Smart Turn once at 0.2 s into a silence. It ends
the turn if P(finished) > 0.5; otherwise it ends after 3 s of silence. The
fallback is swept from 1–5 s for the curve; fixed timeouts are swept from
0.3–5 s. The final rule pins `smart-turn-v3.2-gpu.onnx` to SHA-256
`ab8dc64b88713f90b571c15b714bd1330e6c883cad8763dacf65c9376dc539be`.
Use mean delay on the 57 AI-labelled real endings, not the median.
See the [fixed rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md).

## Final held-out test — AI-rated

[Final experiment](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-26-1616-mattia-final-test.md)
(commits 0b0a1e1, 383889b) and [label freeze](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1614-mattia-ai-labels-frozen.md):
300 held-out pauses, 83 speakers; 298 scored, 2 unusable. 123 blocks
(55 speakers), including 59 silent and 64 audible blocks, 118 natural pauses,
57 real endings. Frozen label SHA-256
`52b24c1bd658f33bec41eaa15b84126d6d6c846a3b4113ce2b37b76d1b16340f`.

| Policy | Mean wait | AI-rated blocks ended (95% CI) |
|---|---:|---|
| Timer 0.7 s | 0.70 s | 74/123 = 60% [49, 70] |
| Smart Turn as shipped | 1.33 s | 12/123 = 10% [5, 16] |
| Timer at same wait | 1.33 s | 21/123 = 17% [10, 26] |

Difference at equal wait: 7 percentage points [−2, +17], **no clear
advantage**. Secondary latency estimate: 778 detected candidate endings
across 78 podcast episodes, 372/778 recognised at 0.2 s, mean wait 1.66 s
with fallback. At that delay both policies end 10% of AI-rated blocks
(difference 0 points [−9, +9]). Speaker changes may include interruptions;
neither estimate is human-verified. The equal-delay intervals exclude
uncertainty in the delay estimate and assume no one else speaks during the wait.

Silent blocks: 44/59 (75%) timer vs 2/59 (3%) Smart Turn; natural pauses:
70/118 (59%) vs 16/118 (14%). There is no evidence blocks are
disproportionately cut off compared with natural pauses in this sample.

Two copies of the same AI agreed on 258/300 labels (86%); consistency is
not correctness. No human rated test pauses for us in this run. AI missed
5 of 13 hard blocks in the exploratory ear check. A post-hoc comparison with
dataset annotators is only clip-level, not pause-level validation. Podcast
speech differs from assistant commands; VAD misses some non-silent blocks.
The fractions describe sampled pauses, not all requests. No new training,
re-scoring or tuning on the frozen test. Shorter-limit comparisons in the
report are exploratory; they are not confirmed improvements.

## Video plan

See [VIDEO-SCRIPT.md](VIDEO-SCRIPT.md). Use a permission-cleared clip and measured
endpoint decisions if available. Otherwise use a team-owned transparently labelled simulated
pause and clearly separate the real AI-rated benchmark from the illustrated interaction. Do not claim a trained model
or an evaluated live voice assistant.

## Before releasing

The bundled JSON matches the final experiment. Obtain written audio
permission, confirm the actual endpoint outputs, pinned model artifact and scoring rule with Mattia, verify
Devpost requirements, and test the final page on the other team member's machine.
The repo remains private until the team explicitly approves publication.

## Tests

Run `node demo/test_logic.cjs` for DOM-adapter interaction checks and
`python demo/test_demo.py` for a real-browser smoke test (requires Python
Playwright and an installed Chromium; optionally set CHROMIUM_PATH). Test
fixtures are invented and are never shipped as experimental results.
