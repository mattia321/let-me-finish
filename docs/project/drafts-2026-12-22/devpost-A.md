# Devpost draft, version A (our model)

Use only if the conditions in [pitch-options.md](pitch-options.md) are met. Fill or delete every [PLACEHOLDER].
Claim status is in [claims-check.md](claims-check.md).

**Name:** Let Me Finish
**Track:** AI for Social Good
**Tagline:** A turn detector made to wait through a stuttering block.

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
delay to 4.9% at 1,670 ms, 2.5% at 2,190 ms and 0.8% at 3,100 ms. That is the most important work before ours. It
shows the problem can be reduced, and that the price was a longer wait.

We are after fewer cut-offs while the wait stays short. [WHETHER WE REACHED THIS, test set] We use public data, our
code can be rerun, and we compare with an open turn detector. Our figures cannot be set directly beside theirs,
because the speech, the systems and the measures differ.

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
- Smart Turn v3.2 itself uses a Whisper Tiny encoder
  ([benchmark page](https://huggingface.co/pipecat-ai/smart-turn-v3/blob/main/benchmarks/smart-turn-v3.2-cpu.md)), so
  our architecture is not new. What we work on is training and measuring on stuttered speech.

Early check, on training and validation speakers, not the test set: AUC 0.768 for our quick model against 0.705 for
Smart Turn ([check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md)). We then tested that result
([control tests](../../experiments/2026-12-22-2215-mattia-check2-control.md), exploratory):

- The model's score adds to silence length: 0.681 to 0.783, gain +0.102 [+0.050, +0.152].
- It beat a control that hears only the silence in every comparison.
- Simple numbers alone (show, clip position, noise and so on) reached 0.693 without using the speech.
- Comparing only pauses of the same show with a similar noise floor, the gain over Smart Turn (+0.069) and over
  silence length (+0.111) had intervals that include zero.

No label in these tests was checked by ear, and we do not know what the model uses. [SETTLING TEST RESULT]

## Challenges we ran into
- Many podcast episodes in the dataset are no longer online.
- A block label covers a whole 3-second clip, not the exact pause.
- Real turn endings had to be found: [HOW ENDINGS WERE FINALLY FOUND].
- Our silence-only control was not at chance, and simple numbers explained more than we liked.

## Accomplishments we're proud of
- We wrote down our go or no-go limits before we saw the results.
- We report the baselines next to our model, including where they do well.
- We tested our own result and publish what weakened it.
- [HEADLINE RESULT, test set]

## What we learned
Smart Turn already does far better than a 0.7 s timer on block pauses: it ended the turn in 15.1% of them when asked
once at 0.2 s, against 68.1% for the timer
([check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md)). It did not do worse on blocks than on
natural pauses. So the room left to improve is smaller than we expected.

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
