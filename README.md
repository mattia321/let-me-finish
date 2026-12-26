# Let Me Finish

**How often do voice systems cut people off while they are stuttering?** A benchmark for the part of a voice assistant that
decides you have finished speaking.

When you talk to a voice assistant, something has to decide that your turn is over. Often that is a timer: after a fixed
stretch of silence, it answers. Some people who stutter have *blocks*, moments where the word is stuck and there may be no sound
at all. To a timer, a block looks like the end of the sentence.

This is a measured problem. In a [2023 study by researchers at Apple](https://arxiv.org/abs/2302.09044) with 41 people who have a
moderate or severe stutter, a baseline system trained on general speech cut off 23.8% of requests on average, and more than half
of them for 7 people. Teams who build voice products today can choose between a timer and open turn-detection models. We built an
open benchmark that shows what that choice means for people who stutter.

ForgeHacks December 2026 · AI for Social Good · Mattia and Lars

## Result
<!-- RESULT: final test, scored once -->
**Final test, AI-rated: 123 blocks from 55 speakers we had never used before.** An AI that listens to audio labelled every pause. We
have not checked these labels by ear. As a rough check, they follow the dataset's human annotators: the AI called 25% of the pauses a
block where none of three annotators heard one in the clip, and 79% where all three did.

| System | Blocks it cuts off | 95% interval | Mean wait after a real ending |
|---|---|---|---|
| Timer, 0.7 s of silence | 74 of 123 (60%) | 49 to 70% | 0.70 s |
| [Smart Turn v3.2](https://github.com/pipecat-ai/smart-turn), an open turn detector, as shipped in Pipecat | 12 of 123 (10%) | 5 to 16% | 1.33 s or 1.66 s* |
| Timer that waits as long as Smart Turn, 1.33 s | 21 of 123 (17%) | 10 to 26% | 1.33 s |
| Timer that waits as long as Smart Turn, 1.66 s | 12 of 123 (10%) | 3 to 18% | 1.66 s |

- **A short timer is a bad choice.** At 0.7 s it ended most blocks; Smart Turn ended 50 percentage points fewer (39 to 60).
- **But Smart Turn's gain may come from waiting longer.** Against a timer with the same average wait, we found no clear advantage:
  7 points (-2 to +17) at 1.33 s, 0 points (-9 to +9) at 1.66 s.
- **Waiting has a price.** In both estimates, Smart Turn missed 40 to 52% of real endings at first, and then the person waits 3 s.

\* 1.33 s from 57 AI-labelled endings, 1.66 s from [778 endings found by speaker detection](docs/experiments/2026-12-26-1342-mattia-reply-delay.md),
which nobody checked by ear. All numbers, including shorter time limits: [final test](docs/experiments/2026-12-26-1616-mattia-final-test.md).
<!-- /RESULT -->

## How the benchmark works
1. **Find pauses.** We take podcast speech by people who stutter ([SEP-28k](https://github.com/apple/ml-stuttering-events-dataset)
   and its [extended speaker labels](https://github.com/th-nuernberg/ml-stuttering-events-dataset-extended)) and let
   [Silero VAD](https://github.com/snakers4/silero-vad) find silences of at least 0.3 s.
2. **Listen.** SEP-28k labels whole 3-second clips, not pauses. In our ear check only 28 of 50 pauses in "block" clips were
   blocks. So each test pause is labelled by ear, without seeing any system's answer: silent block, audible block, natural pause
   or real ending. For this result an AI did that: two raters per pause, a third where they disagreed (42 of 300). We had planned
   human labels and [changed that](docs/decisions/2026-12-26-1242-mattia-ai-rates-the-test.md) before scoring.
3. **Freeze, then score once.** 300 pauses from 83 speakers whom we never used before, at most 15 per speaker. The label file's
   hash and the [scoring rule](docs/decisions/2026-12-26-1201-mattia-scoring-rule.md) are committed before the only run.
4. **Measure both sides.** Waiting longer always cuts off fewer people. So we report how often a system ends the turn during a
   block **and** how long it waits after a real ending, and compare systems at the same delay.

## Try it
The demo page replays the decisions of both systems on the same recording. It needs only Python:

```
python -m http.server 8000 --directory demo
```

Then open http://localhost:8000. See [demo/README.md](demo/README.md).

Run the systems on your own recording (needs Python 3.11+ and ffmpeg; the first run downloads the model). Leave about 4 s of
quiet at the end:

```
pip install -r requirements.txt
PYTHONPATH=src python -m lmf.demo_clip recording.wav
```

In PowerShell, set the path first: `$env:PYTHONPATH="src"`.

## Rebuild the benchmark
Audio and labels stay out of this repo: the recordings belong to the podcasts, and they are the voices of people who stutter.
Set `LMF_DATA` to a folder outside the repo, `PYTHONPATH=src`, then:

| Step | Command |
|---|---|
| Download labels and the episodes that are still online (220 of 385 on Dec 22) | `python -m lmf.download` |
| Find pauses | `python -m lmf.pauses` |
| Check our Smart Turn setup against its published accuracy | `python -m lmf.check_smart_turn` |
| Make the listening page for the test | `python -m lmf.listen test` |
| Score frozen labels once | `python -m lmf.final_test score labels.csv "who rated"` |
| Tests | `python -m pytest` |

## What did not work
We first wanted to train our own detector that hears *how* speech stopped. A small model on Whisper features beat Smart Turn on
unchecked labels (AUC 0.768 against 0.705). But a control that heard only the silence scored 0.610, not the 0.5 it should have,
so part of the gain may come from the recordings and not from the speech. We do not submit that model. See
[check 2](docs/experiments/2026-12-22-2210-mattia-check2-features.md) and its
[control](docs/experiments/2026-12-22-2215-mattia-check2-control.md).

## Limits
- Podcast talk is not the same as speaking a command to an assistant.
- We only see blocks with a silence of at least 0.3 s. Many blocks have sound, and repetitions are not covered.
- Telling a block from a thinking pause by ear is hard. In our ear check, a person and an AI agreed on "block or not" for 11 of
  the 16 hardest pauses, and the AI missed 5 of 13 blocks. **The final labels come from that AI**, so the result needs a human check.
- Blocks were not cut off more often than natural pauses in the same speech (timer 60% against 59%, Smart Turn 10% against 14%).
  We measure pauses in the speech of people who stutter, not an effect of blocks alone.
- We test one timer rule and one open model with its default settings, not Siri, Alexa or any other product.
- People who stutter did not take part in building this. That is the first thing we would change next.

## Prior work, credits and licenses
[Lea et al. 2023](https://arxiv.org/abs/2302.09044) measured this problem and tuned a system for it.
[Musthafa and Mahapatra 2025](https://par.nsf.gov/servlets/purl/10666387) proposed adaptive turn-taking for people who stutter.
What we add is a test that others can run on open tools. Data and model licenses are in [data/README.md](data/README.md),
earlier work in [DISCLOSURE.md](docs/DISCLOSURE.md). Code and texts were written with AI coding agents (Claude Code for Mattia,
Vanta for Lars), directed and checked by us.
