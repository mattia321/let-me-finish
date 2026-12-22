# Devpost draft, version B (benchmark and personal timer)

Fill or delete every [PLACEHOLDER]. If the personal timer is not built and tested, remove every part marked (TIMER).
Claim status is in [claims-check.md](claims-check.md).

**Name:** Let Me Finish
**Track:** AI for Social Good
**Tagline:** How often does a voice system stop listening during a stuttering block? We measured it.

## Inspiration
Many voice assistants decide you are done after a stretch of silence. Some people who stutter have blocks, where the
sound stops for a moment in the middle of speaking. A timer can take that for the end and reply too early.

Apple researchers studied this (Lea et al., 2023, https://arxiv.org/abs/2302.09044). In their study, on average 23.8%
of utterances were cut off, and for 7 of 41 participants it was more than half. We wanted to know how open tools do
today, on the same speech, side by side.

[WHY WE CARE: one or two true sentences from Mattia and Lars]

## What it does
- **A benchmark you can rebuild.** Code that finds silent pauses in public stuttered speech and checks when a system
  ends the turn. It covers two systems: a silence timer and Smart Turn v3.2.
- **(TIMER) A timer that learns your pauses.** It sets how long to wait from your own earlier pauses. Until it has
  heard you, it uses a default: [DEFAULT TIMER AND METHOD].

First results, on training and validation speakers, silent pauses of at least 0.3 s
([check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md)):

| Turn ended during the pause | In block clips (689 pauses, 93 speakers) | Natural pauses (394, 66 speakers) |
|---|---|---|
| 0.7 s timer | 68.1% [64.2, 71.5] | 65.7% [59.7, 70.8] |
| Smart Turn, asked once at 0.2 s | 15.1% [11.8, 19.1] | 16.8% [13.0, 21.4] |
| Smart Turn, asked repeatedly from 0.2 to 2.5 s | 22.8% [18.5, 27.3] | 23.6% [18.6, 29.8] |

Brackets are 95% intervals. These are shares of pauses, not shares of requests. Nobody had listened to the pauses when
this was measured.

On test speakers, at a median reply delay of [MEDIAN DELAY, test set]:

| System | Silent blocks cut off |
|---|---|
| Silence timer | [CUT-OFF RATE, timer, test set] |
| Smart Turn v3.2 | [CUT-OFF RATE, Smart Turn, test set] |
| (TIMER) Personal timer | [CUT-OFF RATE, personal timer, test set] |

[DEMO LINK, not built yet]

## How we built it
- SEP-28k: public podcast speech from people who stutter, with block labels from annotators.
- Silero VAD finds the silences. Official test speakers are kept apart.
- Smart Turn runs as published, at its default threshold. On 600 English samples of its public test data our setup
  reached 95.2% accuracy, close to the published 94.26% on 7,820
  ([check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md)).
- (TIMER) [HOW THE PERSONAL TIMER WORKS AND HOW IT WAS TUNED]

## Challenges we ran into
- Many podcast episodes in the dataset are no longer online.
- A block label covers a whole 3-second clip, not the exact pause.
- We tried a small model of our own on Whisper-tiny features. It passed our first limit, but a control that hears only
  silence scored 0.610 where it should be near chance (0.5)
  ([check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md)). So we do not build our claims on it.
  [OUTCOME OF LOOKING INTO THE CONTROL]

## Accomplishments we're proud of
- We wrote down our go or no-go limits before we saw the results.
- We report what did not work.
- [HEADLINE RESULT, test set]

## What we learned
We expected an open turn detector to struggle with blocks. It did far better than a 0.7 s timer, and it did not do
worse on blocks than on natural pauses. Asked once, it still ended the turn in about one block pause in seven.

Limits: [EAR CHECK RESULT]. Only two systems. Silent pauses only. Podcast talk is not the same as short commands.
[REPLY DELAY ON REAL ENDINGS, test set]

## What's next
- Ask people who stutter what a good wait feels like, and record commands with their consent.
- Add more turn detectors to the benchmark.
- A model trained on stuttered speech, once we trust its evaluation.

## Built with
Python, PyTorch, Silero VAD, Smart Turn v3.2, ONNX Runtime, Transformers, Whisper-tiny, scikit-learn, NumPy, pandas,
SEP-28k, SEP-28k-Extended, [OTHER TOOLS ADDED BEFORE SUBMISSION]. We wrote code and drafts with AI coding agents.

Data credit: SEP-28k labels and SEP-28k-Extended are CC BY-NC 4.0. The audio belongs to the podcast owners and is not
in our repo. [REPO LINK] [VIDEO LINK]
