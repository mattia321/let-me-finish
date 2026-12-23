# Submission copy — draft, not for publishing yet

## Devpost hook
A voice assistant should know when a person is finished speaking, not simply
when they have stopped making sound.

## Inspiration
For people who stutter, a silence in the middle of a sentence may be a block, not
the end of a turn. Fixed timeouts can interrupt before the speaker is ready.
Research by Lea et al. (2023) documented this failure mode:
[From User Perceptions to Technical Improvement: Enabling People Who Stutter to Better Use Speech Recognition](https://arxiv.org/abs/2302.09044).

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

## Internal release checklist (not part of Devpost copy)

Verified 23 Dec against the [official submission requirements](https://forgehacks-december-2026.devpost.com/#requirements)
and [rules](https://forgehacks-december-2026.devpost.com/rules).

- [ ] Final title, short description, AI for Social Good track and both teammates listed.
- [ ] Public demo video (maximum 3 minutes). Record the local demo with the permission-cleared clip and final aggregate results loaded; verify the uploaded video plays for a logged-out viewer.
- [ ] Source and reproducible README accessible to judges, either public or via the organizer's documented private-sharing route. Review for sensitive data and permissions before sharing.
- [ ] Written project description explains the problem, target users, technical approach, AI use, measured impact and limitations. Include any reused work and relevant credits; AI coding assistance is permitted.
- [ ] Optional screenshots, architecture diagram or deployment link. A hosted link is not mandatory. If included, bundle only approved demo assets and verified final aggregate results, then test first load, Play, audio, curves and mobile layout in a fresh logged-out browser. Local file imports do not persist on a judge's first visit; never present the scripted illustration as measured output.

Team target: 26 Dec 20:00 CET. Official deadline: 27 Dec 18:00 CET.
Prioritize the required video and source access over optional hosting.
Review the final submission together before publishing.
