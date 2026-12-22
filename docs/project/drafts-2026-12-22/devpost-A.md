# Devpost draft, version A (our model)

Use only if the conditions in [pitch-options.md](pitch-options.md) are met. Fill or delete every [PLACEHOLDER].
Claim status is in [claims-check.md](claims-check.md).

**Name:** Let Me Finish
**Track:** AI for Social Good
**Tagline:** A turn detector made to wait through a stuttering block.

## Inspiration
Many voice assistants decide you are done after a stretch of silence. Some people who stutter have blocks, where the
sound stops for a moment in the middle of speaking. A timer can take that for the end and reply too early.

Apple researchers studied this (Lea et al., 2023, https://arxiv.org/abs/2302.09044). In their study, on average 23.8%
of utterances were cut off, and for 7 of 41 participants it was more than half. A longer timer helps, but everyone
then waits longer. We wanted to wait only when waiting is needed.

[WHY WE CARE: one or two true sentences from Mattia and Lars]

## What it does
While you are silent, Let Me Finish estimates whether you have finished. If not, it keeps listening. A time limit
always ends the turn in the end: [CAP, seconds, chosen on validation data].

It covers silent pauses only. A block with tension or sound may never look like a pause to it.

On pauses from test speakers, at a median reply delay of [MEDIAN DELAY, test set]:

| System | Silent blocks cut off |
|---|---|
| Silence timer | [CUT-OFF RATE, timer, test set] |
| Smart Turn v3.2 | [CUT-OFF RATE, Smart Turn, test set] |
| Let Me Finish | [CUT-OFF RATE, ours, test set] |

Gain over Smart Turn: [GAIN AND 95% INTERVAL, test set], from [NUMBER OF BLOCKS AND SPEAKERS, test set].

[DEMO LINK, not built yet]

## How we built it
- We used SEP-28k, public podcast speech from people who stutter, with block labels from annotators.
- Silero VAD finds the silences. Whisper-tiny, frozen, turns the last 8 seconds of audio into features.
- [FINAL MODEL HEAD AND INPUTS. Today it is a logistic regression.]
- We compare against a silence timer and Smart Turn, and we split speakers between training and testing.
- Smart Turn is itself Whisper-tiny with a small classifier, so our architecture is not new. What we add is training
  and measuring on stuttered speech.

Early check, on training and validation speakers, not the test set: AUC 0.768 for our quick model against 0.705 for
Smart Turn ([check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md)). A control that hears only the
silence reached 0.610 in the same check. [WHAT EXPLAINED THE CONTROL, and the control's new value]

## Challenges we ran into
- Many podcast episodes in the dataset are no longer online.
- A block label covers a whole 3-second clip, not the exact pause.
- Real turn endings had to be found: [HOW ENDINGS WERE FINALLY FOUND].
- Our silence-only control was not at chance. [OUTCOME]

## Accomplishments we're proud of
- We wrote down our go or no-go limits before we saw the results.
- We report the baselines next to our model, including where they do well.
- [HEADLINE RESULT, test set]

## What we learned
Smart Turn already does far better than a 0.7 s timer on block pauses: it ended the turn in 15.1% of them when asked
once at 0.2 s, against 68.1% for the timer
([check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md)). It did not do worse on blocks than on
natural pauses. So the room left to improve is smaller than we first expected.

Limits: [EAR CHECK RESULT]. Podcast talk is not the same as short commands to an assistant. [FAILURE CASES, test set]

## What's next
- Test with people who stutter, with their consent, and change what they tell us is wrong.
- Short commands, not only podcast talk.
- Blocks that are not silent.

## Built with
Python, PyTorch, Transformers, Whisper-tiny, Silero VAD, Smart Turn v3.2, ONNX Runtime, scikit-learn, NumPy, pandas,
SEP-28k, SEP-28k-Extended, [OTHER TOOLS ADDED BEFORE SUBMISSION]. We wrote code and drafts with AI coding agents.

Data credit: SEP-28k labels and SEP-28k-Extended are CC BY-NC 4.0. The audio belongs to the podcast owners and is not
in our repo. [REPO LINK] [VIDEO LINK]
