# Let Me Finish — what we know (2026-12-20)

ForgeHacks December 2026 · Track: **AI for Social Good** · Team: **Mattia and Lars** · Build window Dec 20 12:00 PM ET to Dec 27 12:00 PM ET.
Chosen from ~200 ideas: blind panel #1 (7.53/10, judged by Opus, Sonnet and Fable), deep Opus review's final pick
(estimated 35% chance of top 3 in the track with solid execution). Idea originally by a Fable subagent.
Details: [idea-selection/](idea-selection/). This is an overview, not a detailed plan; the plan lives in
[../STATUS.md](../STATUS.md). Changes to the idea are recorded as decisions in [../decisions/](../decisions/).

## One line
A voice assistant that does not cut off people who stutter: it hears *how* speech stopped, keeps listening during
a stuttering block, and still answers fast after a real ending.

## The problem
- Voice assistants and phone bots decide you are done after a fixed stretch of silence.
- People who stutter (about 1% of adults; source still to cite) often have *blocks*: the sound stops mid-word.
  The assistant takes the block for the end and cuts them off ("Sorry, I didn't catch that").
- Apple's own study (Lea et al., 2023) found some participants lost a large share of their requests this way
  (figure to quote exactly; Fable's note: 7 of 41 participants had over half their utterances cut off).
- The usual fix is a longer timeout, which makes every request slower for everyone.

## Who it is for
People who stutter using voice assistants, phone menus and voice bots; and the teams building those systems, who can
drop it in where the fixed silence timer sits today.

## Features (what the product does)
1. **Smart end-of-turn detection.** While you are silent, every 100 ms the model outputs the probability that you are
   finished, based on the last ~3 s of speech before the pause.
2. **"Still listening" state.** During a likely block, the mic stays open and the screen says so, instead of replying.
3. **Fast reply after a real ending.** It answers about half a second after the sentence really ends, so it is not
   simply a longer timer.
4. **Hard 3 s safety cap.** Every turn ends after at most 3 s of silence, whatever the model says.
5. **Drop-in replacement** for the fixed silence timeout (same input: audio and voice activity; same output: "turn over").
6. **Split-screen demo page** (web): standard assistant vs Let Me Finish on the same real clip, with the curves below.
7. **Live microphone button** so judges can try it (a bonus; the recorded clips are the main path).

## The AI
- **Model:** a small causal GRU head (under 1M parameters) on top of frozen **Whisper-tiny** encoder features.
  Causal means it only uses audio up to now, so it can run live.
- **What it learns:** the difference between a pause inside a sentence (block, hesitation) and a real end of turn,
  from the sound before the pause (cut-off mid-word, tension, prosody), not just the silence length.

## Data (two versions exist; still to decide)
- **Fable's original (stronger, per all judges):** train and test on real stuttered speech from **SEP-28k**
  (385 public podcast episodes with people who stutter; 28k clips labelled by three annotators as block,
  prolongation, natural pause and more), using the speaker-exclusive splits of SEP-28k-Extended. A pause in a
  block-labelled clip = "not done"; a pause followed by a speaker change (pyannote diarization) = "done".
- **Pipeline-evolved version:** train only on **LibriSpeech** with exact labels (natural pauses = not done,
  utterance ends = done) plus synthetic blocks spliced in (0.4-3 s silence or breath at word onsets); SEP-28k is
  used only for testing. The judges flagged that synthetic blocks may not transfer to real stuttering.
- **Opus's top suggestion:** with consent, have 3-6 people who stutter record about 20 assistant-style commands
  each (r/Stutter, stuttering associations, friends), report results on those too, and quote one user.
- **Test set:** about 300 real pauses from held-out SEP-28k speakers, hand-checked with one written rule
  ("would a listener reasonably reply now?"), frozen before any tuning.

## Baselines and the headline number
- **Baseline 1 (how assistants work today):** Silero VAD plus a fixed silence timeout, swept from 0.3 s to 3 s.
- **Baseline 2:** the open **Smart Turn** endpointing model, which has no stutter training.
- **Headline metric:** cut-off rate on blocks *at the same median response delay*, plus the whole
  cut-off vs delay curve with bootstrap 95% confidence intervals.

## Demo (the 10-second moment)
A real held-out clip where the speaker stops mid-word for 1.5 s. Left: the standard assistant interrupts with
"Sorry, I didn't catch that". Right: Let Me Finish shows "still listening", then replies half a second after the
sentence truly ends. Below: both cut-off vs delay curves.

## Submission deliverables
Working web demo, demo video, README (problem, method, label caveats, results, limits), public code repo.
Pre-existing work is listed in [../DISCLOSURE.md](../DISCLOSURE.md).

## Known risks (from the Opus review and the judges)
1. **SEP-28k has no block timestamps.** Labels cover whole 3 s clips, so pauses must be found and timed by hand;
   300 is about a full day. Many podcast URLs are dead, so only part of the set may be recoverable.
2. **Many blocks are not silent** (tension, breath, glottal noise), so a voice detector may never see a pause.
   The method covers silent blocks only, and the README must say so.
3. **Few real "done" moments** in podcast monologues, which makes measuring delay on real data harder.
4. **Domain gap:** podcast conversation is not short assistant commands.
5. **Synthetic-to-real gap** if training on spliced LibriSpeech blocks.
6. **Smart Turn may already handle blocks fairly well,** which would shrink the gain.

## Day 1 go/no-go test (about half a day)
- Run the SEP-28k download script; count recoverable episodes and block-labelled clips.
- Measure how often a 0.7 s fixed timeout and Smart Turn cut off real blocks.
- Fit a quick logistic regression on pooled Whisper-tiny features for real pauses.
- **Go** if the quick model clearly beats the silence-length-only feature on real pauses. **No-go:** switch to
  the runner-up, Blind Spot (target-aware privacy check for photos blind people send to AI).

## Claims to verify on Day 1
- The exact Apple study figure (Lea et al., CHI 2023) and the ~1% prevalence source.
- SEP-28k license (possibly CC BY-NC) and how much the download script recovers today.
- Whether FluencyBank (TalkBank) or LibriStutter can serve as a second test source, and their licenses.
- Silero VAD (MIT) behaviour on non-silent blocks; Smart Turn license.
- Whisper-tiny encoder on 3 s inputs: feature quality and latency of 100 ms polling.

## Open decisions
- Training data: real SEP-28k pauses, spliced LibriSpeech, or both.
- Whether to collect recordings from people who stutter (needs consent and time).
- Demo stack: plain web page vs. a small assistant with real replies.

## Sources
- Full write-ups and scores: [idea-selection/blind-panel-2026-12-19.md](idea-selection/blind-panel-2026-12-19.md), [idea-selection/opus-review-2026-12-19.md](idea-selection/opus-review-2026-12-19.md)
- Original idea as first written: [idea-selection/original-idea-F1.json](idea-selection/original-idea-F1.json)
- SEP-28k paper: https://arxiv.org/abs/2102.12394 · SEP-28k-Extended: https://github.com/th-nuernberg/ml-stuttering-events-dataset-extended
- Apple study on speech recognition for people who stutter: https://arxiv.org/pdf/2302.09044
