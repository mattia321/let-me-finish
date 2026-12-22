# Devpost draft, version B (benchmark and personal timer)

Fill or delete every [PLACEHOLDER]. If the personal timer is not built and tested, remove every part marked (TIMER).
Claim status is in [claims-check.md](claims-check.md).

**Name:** Let Me Finish
**Track:** AI for Social Good
**Tagline:** How often does a voice system stop listening during a stuttering block? We measured it.

## Inspiration
Some voice systems can end your turn after a set stretch of silence. OpenAI's Realtime API, for example, has a
silence setting with a default of 500 ms, next to a mode that is not based on fixed silence
([API reference](https://developers.openai.com/api/reference/resources/realtime/client-events.md)). Some people who
stutter have blocks, where the sound stops for a moment in the middle of speaking. A timer can take that for the end.

Researchers at Apple studied this ([Lea et al., 2023](https://arxiv.org/pdf/2302.09044)) with 41 people with moderate
or severe stuttering. A baseline endpointer trained on general speech cut off on average 23.8% of each person's
utterances, and more than half for 7 of them.

## What came before, and what is different here
The same authors already tuned the endpointer for people who stutter. Cut-offs fell from 23.8% at a 450 ms median
delay to 4.9% at 1,670 ms, 2.5% at 2,190 ms and 0.8% at 3,100 ms. Adaptive endpointing has also been proposed
([Musthafa and Mahapatra, 2025](https://par.nsf.gov/servlets/purl/10666387)). We did not invent either idea.

What we add is smaller: a measurement of an open turn detector that anyone can download, on public data, with code
you can rerun. Our figures cannot be set directly beside Apple's, because the speech, the systems and the measures
differ.

[WHY WE CARE: one or two true sentences from Mattia and Lars]

## What it does
- **A benchmark you can rebuild.** Code that finds silent pauses in public stuttered speech and checks when a system
  ends the turn. It covers two systems: a silence timer and Smart Turn v3.2.
- **(TIMER) A simple adaptive timer, as one more comparison.** It sets how long to wait from your own earlier pauses.
  The idea is not new. Until it has heard you, it uses a default: [DEFAULT TIMER AND METHOD].

Early results, on training and validation speakers, silent pauses of at least 0.3 s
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
- We run the published Smart Turn v3.2 model at its default threshold. On 600 English samples of its public test data
  our setup reached 95.2% accuracy ([check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md)). The
  published figure is 94.26% on 7,820
  ([benchmark page](https://huggingface.co/pipecat-ai/smart-turn-v3/blob/main/benchmarks/smart-turn-v3.2-cpu.md)).
- We ask it after 0.2 s of silence. That wait is a default of Pipecat's voice detection, not of Smart Turn. Pipecat
  also ends the turn after 3 s of silence. Our table shows the model's answer only, without that 3 s rule.
- (TIMER) [HOW THE PERSONAL TIMER WORKS AND HOW IT WAS TUNED]

## Challenges we ran into
- Many podcast episodes in the dataset are no longer online.
- A block label covers a whole 3-second clip, not the exact pause.
- We tried a small model of our own on Whisper-tiny features. It passed the limit we had set, but a control that hears only
  silence scored 0.610 where it should be near chance (0.5)
  ([check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md)).
- So we tested our own result ([control tests](../../experiments/2026-12-22-2215-mattia-check2-control.md), exploratory). Simple numbers such as show,
  clip position and noise reached 0.693 without using the speech. Comparing only pauses of the same show with a
  similar noise floor, the model's gain over Smart Turn (+0.069) and over silence length (+0.111) had intervals that
  include zero. Its score did add to silence length (0.681 to 0.783, gain +0.102 [+0.050, +0.152]) and beat the
  silence-only control in every comparison. No label was checked by ear, and we do not know what the model uses.
  So we do not build our claims on it.

## Accomplishments we're proud of
- We wrote down our go or no-go limits before we saw the results.
- We tested our own best result and publish what weakened it.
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
