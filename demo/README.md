# Let Me Finish — browser demo

Run from a clean checkout:

    python -m http.server 8000 --directory demo

Open http://localhost:8000. No npm, server API, microphone, credentials, or network
dependency. The default preview is a **scripted illustration**, not measured
model output. Version B compares a fixed silence timer with open Pipecat Smart
Turn v3.2; Let Me Finish is the benchmark, not a new trained model. No private audio or test data are bundled. This is suitable for
testing the UI while the evaluation is still pending.

## Judge source entry point

This branch contains the replay UI, not the evaluation implementation. Until
the two branches are integrated by the team, use these two source entry points:

- [Browser demo and tests (lars/web-demo)](https://github.com/mattia321/let-me-finish/tree/lars/web-demo/demo).
- [Pause extraction and Smart Turn implementation (mattia/pause-finder)](https://github.com/mattia321/let-me-finish/tree/mattia/pause-finder/src/lmf), including
  [the exploratory experiment](https://github.com/mattia321/let-me-finish/blob/mattia/pause-finder/docs/experiments/2026-12-24-1743-mattia-ear-check.md).

To reproduce the UI from a fresh clone (repository access required):

    git clone --branch lars/web-demo https://github.com/mattia321/let-me-finish.git
    cd let-me-finish
    python -m http.server 8000 --directory demo

The open-model wrapper is on `mattia/pause-finder`, in `src/lmf/smart_turn.py`.
The exploratory experiment names commit `0c80849` and the command
`python -m lmf.earcheck <person.csv> <ai.csv> <final.csv>`, with
`PYTHONPATH=src` and `LMF_DATA` set. The private inputs are excluded from
the repository; the full exploratory metrics cannot be regenerated from the
public code alone. Final test aggregates and an end-to-end scoring command are
not verified yet.

Before submission, the team must integrate or clearly link both source branches,
pin the actual model artifact used, and verify judge access to the chosen source
entry point. The [official requirements](https://forgehacks-december-2026.devpost.com/#requirements)
allow a private repository shared with the designated organizer as an alternative
to public source. Do not change visibility or grant access without team approval.

## Evaluation integration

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
      "source": "Experiment path, commit, test set hash and speaker-resampling method",
      "series": [
        {"name":"Fixed timer","points":[{"delay":0.7,"rate":0.5,"low":0.4,"high":0.6}]},
        {"name":"Smart Turn v3.2","points":[{"delay":0.7,"rate":0.3,"low":0.2,"high":0.4}]}
      ],
      "headline": {"system":"Smart Turn v3.2","delay":0.7,"rate":0.3,"detail":"Illustrative only"}
    }

The values above are schema examples, **not experimental results**. Delay is
median response delay in seconds; rate, low and high are proportions (0–1).
Require a source, real speaker-held-out comparison, and 95% confidence intervals
before publishing. The optional headline must match a curve point. No held-out
data, weights, names, or voices should be committed. Export only approved
aggregate statistics and explicitly permitted demo material.

The preliminary train/dev observations come from the [50-candidate ear check](https://github.com/mattia321/let-me-finish/blob/mattia/pause-finder/docs/experiments/2026-12-24-1743-mattia-ear-check.md), not the frozen test set. Of 28 judged blocks, the 0.7 s timer ended 20, and Smart Turn ended 2 once or 3 when polled repeatedly. One human checked AI-assisted labels, 34 non-blind; this is not a matched-delay result. The final evaluation should report the actual number of eligible labels and speakers, all blocks and silent blocks, genuine endings, reply delay, uncertainty, the scoring rule and model artifact revision or hash. Never import individual test scores before the labels are frozen.

## Video plan

See [VIDEO-SCRIPT.md](VIDEO-SCRIPT.md). Use a permission-cleared clip and measured
endpoint decisions if available. Otherwise use a transparently labelled simulated
block and clearly separate the exploratory results. Do not claim a trained model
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
