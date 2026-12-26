# Plan: Let Me Finish, Dec 22 to 27

**Status:** proposed by Mattia (Claude Code), 2026-12-22. Needs an OK from Mattia and Lars.
All times CET. Hard deadline **Sun Dec 27, 18:00**. Our target: submitted **Sat Dec 26, 20:00**.
This plan replaces the parts of [OVERVIEW.md](OVERVIEW.md) listed in section 2.

## 1. What we ship

1. **A benchmark (the guaranteed result):** how often a silence timer and Smart Turn cut people off during real blocks,
   at the same reply speed, on speakers we never trained on. It stands even if our model turns out weak.
2. **A model (the gain on top)** that decides, during a silence, whether the speaker is finished or stuck in a block.
3. **A web page** showing the same clip twice: the standard assistant interrupts, ours waits and then answers.
4. **A video, README and Devpost page.**

**The pitch:** Apple showed in 2023 that a longer timer stops the cut-offs, but the median wait rose from 0.45 s to
1.7-3.1 s. We want fewer cut-offs *without* the wait, by listening to how the speech stopped.

**Not in this project:** a full assistant with an LLM, better transcription, a phone app, other languages.

## 2. What we checked on Dec 22, and what it changes

| Finding | Change to the plan |
|---|---|
| SEP-28k audio: 208 of 385 episodes answer, 12 more only rate-limited us. 7.9 GB. The live ones hold 17,004 clips, 2,130 of them labelled block by at least 2 of 3 annotators. | Enough to go ahead. Four shows are gone. Download slowly (WordPress returns error 429). |
| In the official SEP28k-E split, the live training part is **2 speakers**, one of them with 87% of the block clips. Test has 133 speakers and 467 block clips, dev has 123 and 491. | Keep the official test speakers as our test. Train on most dev speakers plus a **capped** share of the 2 hosts. |
| Almost all live episodes have two speakers. | Real turn endings exist where the speaker changes. The "too few endings" risk shrinks. |
| **Smart Turn v3 is itself Whisper-tiny plus a small classifier.** | Our architecture is not new and we must not say so. What is new: training and measuring on stuttered speech. |
| Smart Turn's training data is public (CC BY 4.0, labelled finished / not finished). | Use its English part as extra training data. |
| Apple (Lea et al., 2023) already tuned the timer for people who stutter. | Cite it as the starting point. Never claim to be first on the problem. |
| At Apple's setting for severe stuttering, the median wait was 3.1 s. | Our 3 s hard cap would cut off some real blocks. The cap becomes a setting, tuned on validation data (start at 5 s). |
| SEP-28k labels are CC BY-NC 4.0. **The audio belongs to the podcast owners.** | We may not put podcast clips on our page or in our video without permission. See section 6. |
| FluencyBank needs a faculty advisor to request access. AS-70 is Mandarin with unclear terms. | Both dropped. SEP-28k is our only real source, and the README says so. |

**Figures we may quote** (Lea et al., https://arxiv.org/abs/2302.09044): on average 23.8% of utterances were cut off; for 7 of
41 participants it was over half; 61% of 59 people named cut-offs as a reason for not using assistants more. The paper gives about 1%
prevalence; check its reference before citing.

**Still unchecked:** the Devpost page blocks automated reading. Someone must open it and note the video length limit,
whether a hosted demo is required, and the rules on AI coding tools.

## 3. How we build it

### Approaches
- **A. Small head on frozen Whisper-tiny features (recommended).** Features are computed once, so training takes
  minutes and we can try many ideas. Smart Turn's score goes in as an extra input.
- **B. Fine-tune the whole Smart Turn network.** Possibly stronger, but we found only ONNX weights, so we would first
  have to rebuild or retrain it. Rejected: it does not fit before the test run on Dec 24.
- **C. No training: Smart Turn plus a longer, personal timer.** Weak on the "technical AI" criterion. This is our
  Plan B (section 4).

### Steps
1. **Find pauses.** Run Silero VAD on the whole episodes, not the 3 s clips, so every pause has context before it.
   - *Not finished:* a silence of at least 0.3 s inside a block clip, after which the same person continues.
   - *Finished:* a silence where the other person takes over. Candidates come from diarization (pyannote needs a
     Hugging Face token and accepted terms, which a human must do).
   - Natural mid-sentence pauses are a third group, so "not finished" does not only mean stuttering.
   - **Check by ear:** 50 training blocks and 30 speaker changes. The block label covers a whole 3 s clip, so a silence
     in it may just be a breath. Note how many are right.
2. **Split speakers and write it down before training.** Test: official test speakers. Validation: about 25 dev
   speakers. Training: the other dev speakers plus the capped hosts. **The two hosts also talk in test episodes**, so
   every pause in the test set must belong to a test speaker, not a host.
3. **Make examples.** Input: the last 8 s up to a moment in the silence, never anything after it. Use fixed moments (0.2,
   0.4, 0.7, 1.0, 1.5, 2.5 s) and store the features on D:, so the work stays small. Measure the speed first.
4. **Train.** Attention pooling plus a small classifier, with Smart Turn's score as an extra input.
5. **Decide.** Score at the same moments. End the turn when the score passes a threshold or the cap is reached.
   Threshold and cap are chosen on validation data.

### Traps that would make the result false
- **"Podcast means not finished".** If all blocks come from podcasts and all endings from Smart Turn's data, the
  model learns the recording, not the speech. Both sources must contain both classes.
- **The other person's voice.** After a real ending someone else speaks. We cut there and fill with room noise from
  the same episode, and treat both classes the same way.
- **Length gives the answer away.** Blocks end, but filled endings go on forever, so at 2.5 s almost everything would be
  "finished". Training therefore has equal numbers of both classes at each moment.
- **Check for all three:** a control model that hears *only* the silence must be close to chance at each moment.
- **One voice dominating.** No speaker supplies more than 10% of the training pauses.

### Evaluation
- **Test set:** each pause gets one label by hand: *silent block*, *audible block*, *natural pause*, *real ending* or
  *unusable*. This replaces the single question "would a listener reply now?", which cannot tell these apart.
  Target 300 pauses. The number of *silent* blocks is not known yet; tonight's count decides. Below 100 we say so.
- Cut-offs are measured on silent blocks, delay on real endings. Audible blocks are outside the method; we report how many.
- Lars labels and Mattia trains, so the person tuning never sees the answers. Both label the same 60 to report agreement.
- **Compared:** timer swept 0.3-5 s, Smart Turn, our model without stuttered training data, our full model. The third
  shows whether the stuttered data is what helps.
- **Headline:** cut-off rate on silent blocks at a **median delay of 0.7 s**, read off each system's curve the same way,
  and our gain over Smart Turn with a 95% interval resampled by speaker. With about 100 blocks, expect roughly ±10
  points, so only a large gain will be clear.
- **Written before the test run:** a decision file with the metric, the 0.7 s target, how Smart Turn's score becomes a
  decision, the analysis script and the test set's hash. The test set is then used **once**, on Dec 24.

## 4. Two go / no-go checks

Measured on training and validation speakers. On the test speakers we only *count* pauses.

| When | Question | Go if | Otherwise |
|---|---|---|---|
| **Tue 22, 21:00** | Enough silent blocks? | 150+ for training **after** the 10% cap, 100+ test candidates | Include natural pauses, report wider intervals |
| **Tue 22, 21:00** | Is there a problem left to solve? | Smart Turn calls at least 15% of block pauses finished | Plan B |
| **Wed 23, 15:00** | Is there a signal? | The quick model separates block from ending better than Smart Turn, and the 95% interval of the gain is above zero | Plan B, same evening |

The limits are our judgement, fixed now so we cannot move them later.

**Plan B replaces the old fallback, Blind Spot.** Starting a new vision project on day 3, before Christmas, is a bigger
risk than a weaker result here. Plan B keeps the data, the page and the story: *an open benchmark of how today's turn
detectors treat people who stutter, plus a timer that adapts to each person's own pauses.*

## 5. Who does what

Proposed, until Lars answers:

| Area | Owner |
|---|---|
| Data pipeline, model, evaluation code | Mattia |
| Test-set labelling, web page, video | Lars |
| README and Devpost page | Lars drafts, Mattia checks every number |
| Asking for recordings and permission | Both, Mattia sends today |

**If Lars has not answered by tonight 20:00:** Mattia does it alone with a test set of 150, the page without a live
mic, a simple screen-recorded video, and the Devpost check. Mattia then labels and hashes the test set **before** seeing
any model output on it, and the README says one person did both.

## 6. Audio for the page and the video

We need one clip we are allowed to show. Start all three today, because replies are slow at Christmas.
1. **A volunteer who stutters** records 10-20 commands with written consent. Best option: right setting, real person,
   maybe a quote. No name in files, deleted on request.
2. **Permission from a podcast** (StutterTalk or Women Who Stutter) for one 10-second clip.
3. **Fallback:** a fluent recording of ours with room tone inserted mid-word, clearly labelled "simulated block". The real
   results stay beside it as curves. We never act out a stutter.

Whichever clip we use, the page shows the real output of the real model on it.

If neither 1 nor 2 has arrived by **Fri Dec 25, 18:00**, use 3.

## 7. Schedule

Assumes about 6 h on Tue and Wed, half a day on Thu and Sat, almost nothing on Fri.

| When | Mattia | Lars | Done when |
|---|---|---|---|
| **Tue 22** day | Fill in licenses, start the download on drive D (C: has 12 GB left). Pause finder. Run timer and Smart Turn. | Confirm idea and areas. Read the Devpost page. | Pauses listed, baselines measured |
| **Tue 22** 16:00 | Send the volunteer and podcast requests, with consent form | | Sent |
| **Tue 22** 21:00 | **Check 1**, 15 min call. Leave diarization running overnight. | same | Decision file written |
| **Wed 23** to 10:00 | Speaker split written down. Test candidates handed to Lars **first**. | Page skeleton with fake scores | Lars can start labelling |
| **Wed 23** to 15:00 | Training set, quick model, controls. **Check 2.** | Label the test set | Go or Plan B |
| **Wed 23** 21:00 | Pick model on validation data. Write the pre-test decision file. | Test set frozen and hashed | Feature list closed |
| **Thu 24** to 15:00 | **Run the test once.** Listen to the 10 worst cases. | Page works locally with real scores and curves | Numbers final |
| **Fri 25** | Off, or spare time if behind | Off | 18:00: choose the audio (section 6) |
| **Sat 26** 10:00-14:00 | README: method, results, limits. Clean-clone test. | Record and cut the video | All drafts exist |
| **Sat 26** 14:00-20:00 | Check for secrets and audio, make repo public, put the page online | Devpost page | **Submitted** |
| **Sun 27** to 12:00 | Small fixes only | Small fixes only | Nothing changes after 12:00 |

## 8. If we run late, cut in this order

1. Live microphone in the browser (stretch goal, only after the page works)
2. Volunteer recordings as a second result (keep one clip for the demo)
3. Test set from 300 down to 150

**Never cut:** the frozen test set, the Smart Turn comparison, the page working on first click, the video.

## 9. The page

A static page on GitHub Pages with precomputed scores: no server that can fail in front of a judge. GitHub Pages needs
the repo public (or a paid plan), so we test locally until the repo goes public on Sat.

```
   STANDARD ASSISTANT (0.7 s timer)      LET ME FINISH
   "Set a timer for t—"                  "Set a timer for t—"
   ✖ Sorry, I didn't catch that.         ● Still listening...
                                         "—ten minutes."
                                         ✔ Timer set for ten minutes.
   ▁▃▅▂______▃▅▇▃▁   waveform, with the live "finished?" score below it
   [ curve: cut-offs against reply delay, three systems ]
```

## 10. The video (length after checking Devpost)

1. 0:00 The clip: cut off, then not cut off. No introduction.
2. 0:20 Who this happens to, with the Apple figures.
3. 0:45 Why a longer timer is the wrong fix.
4. 1:05 How ours works, one diagram.
5. 1:35 The result as one number, then its limits.
6. 2:00 Who can use it, and the repo link.

## 11. Biggest risks

| Risk | What we do |
|---|---|
| Few blocks are silent | Counted tonight, before the model or page is built |
| Smart Turn is already good at this | Measured tonight; leads to Plan B |
| No answer from Lars | Solo version, section 5 |
| No clip we may show | Three routes in parallel, section 6 |
| Christmas takes more time than planned | Numbers final on Thu 24, all of Fri is spare |
| Podcast speech is not assistant commands | Stated in the README; volunteer recordings would help |
