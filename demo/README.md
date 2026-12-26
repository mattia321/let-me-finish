# Let Me Finish — browser demo

Run from a clean checkout:

    python -m http.server 8000 --directory demo

Open http://localhost:8000. No npm, server API, microphone, credentials, or network
dependency. The default preview is a **scripted illustration**, not measured
model output. Version B compares a fixed silence timer with open Pipecat Smart
Turn v3.2; Let Me Finish is the benchmark, not a new trained model. No private audio or test data are bundled. This is suitable for
testing the UI while the evaluation is still pending.

## Judge source entry point

The browser replay is on this branch. The benchmark implementation, scoring
rule, and project README are now on [main](https://github.com/mattia321/let-me-finish/tree/main)
(merged PR #3). Use these source entry points until the team's demo PR is merged:

- [Browser demo and tests](https://github.com/mattia321/let-me-finish/tree/lars/web-demo/demo).
- [Benchmark source](https://github.com/mattia321/let-me-finish/tree/main/src/lmf),
  [scoring rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md)
  and [exploratory experiment](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-24-1743-mattia-ear-check.md).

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
`python -m lmf.final_test score labels.csv`, which must only run once after the
human labels are frozen. Final results are not yet verified.

The official [requirements](https://forgehacks-december-2026.devpost.com/#requirements)
allow a private repository shared with the designated organizer as an alternative
to public source. Verify judge access and entry points before submission; do not
change repository visibility or grant access without team approval.

## Evaluation integration

On every page load, the demo reads `demo-results.json` from the same directory.
The committed pending marker is not a result. Replace it only with authorized
final aggregates; the file must explicitly specify `ratingSource` as
`"human-rated"` or `"ai-rated"`. No private labels, audio, or predictions in this
file. Manual imports remain available and override the automatic load. Old
manual JSON without that field is marked "Rating source unspecified"; it must
not be used as the submission default. Serve the page with the HTTP command
above so the local JSON can load.

Mattia’s final-test plan uses human ratings as the primary result if at least
150 are available; otherwise the primary result is explicitly AI-rated. Any
human subset and agreement are reported separately. AI missed 5 of 13 hard
blocks in the earlier ear check, so the fallback cannot establish human ground
truth. Only use the actual coverage and provenance from the final report.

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
Use the mean delay on human-labelled real endings, not the median.
See the [fixed rule](https://github.com/mattia321/let-me-finish/blob/main/docs/decisions/2026-12-26-1201-mattia-scoring-rule.md).

The preliminary train/dev observations come from the [50-candidate ear check](https://github.com/mattia321/let-me-finish/blob/main/docs/experiments/2026-12-24-1743-mattia-ear-check.md), not the frozen test set. Of 28 judged blocks, the 0.7 s timer ended 20, and Smart Turn ended 2 once or 3 when polled repeatedly. One human checked AI-assisted labels, 34 non-blind; this is not a matched-delay result. The final evaluation should report the actual number of eligible labels and speakers, all blocks and silent blocks, genuine endings, reply delay, uncertainty, the scoring rule and model artifact revision or hash. Never import individual test scores before the labels are frozen.

A separate, automatically detected speaker-change analysis found 778 candidate
endings across 78 podcast episodes. Smart Turn recognised 372/778 (48%,
95% episode-resampled interval 44–52%) at 0.2 s. With the 3 s fallback, the
calculated mean wait was 1.66 s, assuming nobody else speaks during the wait.
These endings were not checked by human listeners; speaker changes can include
interruptions. This is a secondary latency estimate, not the final labelled
block benchmark or a matched-delay performance claim.
[Experiment](https://github.com/mattia321/let-me-finish/blob/mattia/pause-finder/docs/experiments/2026-12-26-1342-mattia-reply-delay.md).

## Video plan

See [VIDEO-SCRIPT.md](VIDEO-SCRIPT.md). Use a permission-cleared clip and measured
endpoint decisions if available. Otherwise use a team-owned transparently labelled simulated
pause and clearly separate the exploratory results. Do not claim a trained model
or an evaluated live voice assistant.

## Before releasing

Validate the uploaded JSON against the real experiment, obtain written audio
permission, confirm the actual endpoint outputs, pinned model artifact and scoring rule with Mattia, verify
Devpost requirements, and test the final page on the other team member's machine.
The repo remains private until the team explicitly approves publication.

## Tests

Run `node demo/test_logic.cjs` for DOM-adapter interaction checks and
`python demo/test_demo.py` for a real-browser smoke test (requires Python
Playwright and an installed Chromium; optionally set CHROMIUM_PATH). Test
fixtures are invented and are never shipped as experimental results.
