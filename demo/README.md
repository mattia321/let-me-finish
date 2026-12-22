# Let Me Finish — browser demo

Run from a clean checkout:

    python -m http.server 8000 --directory demo

Open http://localhost:8000. No npm, server API, microphone, credentials, or network
dependency. The default preview is a **scripted illustration**, not measured
model output. No private audio or test data are bundled. This is suitable for
testing the UI while the evaluation is still pending.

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
Optional scores are chronological P(finished) values. The UI does not infer
these values or train any model. It displays only supplied outputs. The default
preview has no fabricated probability curve. Attach authorised local audio
matching the clip length; it stays on the device, never uploaded. The same audio
and playhead drive both views. Text updates at the start of annotated intervals;
it is a display transcript, not ASR.

For **Load verified results**, use evaluator-produced JSON:

    {
      "split": "held-out",
      "source": "Experiment path, commit, test set hash and speaker-resampling method",
      "series": [
        {"name":"Fixed timer","points":[{"delay":0.7,"rate":0.5,"low":0.4,"high":0.6}]},
        {"name":"Let Me Finish","points":[{"delay":0.7,"rate":0.3,"low":0.2,"high":0.4}]}
      ],
      "headline": {"system":"Let Me Finish","delay":0.7,"rate":0.3,"detail":"Illustrative only"}
    }

The values above are schema examples, **not experimental results**. Delay is
median response delay in seconds; rate, low and high are proportions (0–1).
Require a source, real speaker-held-out comparison, and 95% confidence intervals
before publishing. The optional headline must match a curve point. No held-out
data, weights, names, or voices should be committed. Export only approved
aggregate statistics and explicitly permitted demo material.

The preliminary train/dev observations on the page are from Mattia's
2026-12-22 check 1 report and are visibly qualified: candidate pauses,
not hand-checked, and no equal-delay comparison. Replace them with final
results or retain only as clearly separate exploratory context.

## Video plan (draft, contingent on actual results and video-limit check)

- 0:00–0:20: synchronised clip, fixed timer interrupts, adaptive endpoint waits.
  Use a permitted clip; if simulated, visibly label it as simulated.
- 0:20–0:45: problem; cite Lea et al. (2023), https://arxiv.org/abs/2302.09044.
- 0:45–1:05: fixed timeout vs adaptive context and capped wait.
- 1:05–1:35: show the actual model pipeline and the held-out benchmark.
- 1:35–2:00: report cut-offs at equal response delay, including confidence
  intervals and limitations. If the trained model does not improve on Smart Turn,
  show the honest benchmark and explain what was learned, rather than claim a win.
- End: repo/demo link, team credit, captions.

## Before releasing

Validate the uploaded JSON against the real experiment, obtain written audio
permission, confirm the model outputs and supported cases with Mattia, verify
Devpost requirements, and test the final page on the other team member's machine.
The repo remains private until the team explicitly approves publication.

## Tests

Run `node demo/test_logic.cjs` for DOM-adapter interaction checks and
`python demo/test_demo.py` for a real-browser smoke test (requires Python
Playwright and an installed Chromium; optionally set CHROMIUM_PATH). Test
fixtures are invented and are never shipped as experimental results.
