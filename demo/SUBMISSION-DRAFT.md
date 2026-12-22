# Submission copy — draft, not for publishing yet

## Devpost hook
A voice assistant should know when a person is finished speaking, not simply
when they have stopped making sound.

## Inspiration
For people who stutter, a silence in the middle of a sentence may be a block, not
the end of a turn. Fixed timeouts can interrupt before the speaker is ready.
Research by Lea et al. (2023) documented this failure mode:
[Designing a Speech Recognition Interface for People Who Stutter](https://arxiv.org/abs/2302.09044).

## What it does
Let Me Finish explores an adaptive endpoint detector for silent stuttering
blocks. The demo compares decisions from a fixed timeout and an adaptive
endpoint on the same input, with synchronised timing and an explicit
"still listening" state.

## How we built it
The evaluation uses voice activity detection and audio features preceding each
pause. We compare against a swept fixed timeout and the open Smart Turn model.
Our planned model uses a small classifier over frozen speech features. The
browser demo reads precomputed predictions and aggregate evaluation curves;
it does not run model inference in the browser.

## What we learned
[Insert final results only after the frozen test run. Name the model commit,
speaker-held-out split and confidence intervals. Compare cut-off rates at
matched median response delay. Report a negative result honestly if necessary.]

## Limits and next steps
The method focuses on silent blocks and does not claim to cover all forms of
stuttering. Podcast conversation is not identical to assistant commands.
Real recordings require permission. A wider, consented evaluation and a live
integration are future work.

## Credits
Mattia and Lars · ForgeHacks December 2026 · AI for Social Good.
Credit the final datasets, model dependencies and AI assistance in accordance
with the event rules. Do not submit this placeholder draft until reviewed.

## README insertion (after final results)
- Problem and primary source.
- Reproducible command and final model version.
- Evaluation method, matched-delay baseline results, 95% confidence intervals.
- To run the static demo: `python -m http.server 8000 --directory demo`.
- Limitations, data/model licences, team, disclosure and demo audio permissions.
