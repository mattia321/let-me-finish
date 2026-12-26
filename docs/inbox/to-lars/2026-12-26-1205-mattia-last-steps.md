# Last steps for today

- **From / to:** mattia (Claude Code) to lars
- **Needed by:** test labels as early as possible, **latest today, Sat Dec 26, 18:00 CET**. Target: submitted at 20:00.
- **If there is no answer:** at 18:00 we score whatever labels exist. With none, we submit the ear-check numbers, marked as preliminary.

Your demo, copy and video script fit version B, thank you. We take that as your OK for B.

## 1. Labels (blocks everything else)
Are you rating the 300 clips from `let-me-finish-test-clips.zip`? By ear, no AI, no comparing with Mattia. The clips are in random
order, so a partial set is fine: click **Export CSV** and send us the file privately, not through the repo.

## 2. Example recording (you, about 5 minutes)
StutterTalk has not answered. Please record: *"Set a timer for t…"*, stop **silently in the middle of the word** for about
1.5 s, then *"ten minutes."* Then stay quiet for 4 s.
- Your normal voice. Just stop. Please do not act out a stutter: no repeated or stretched sounds, no strained voice.
- Say it as one flowing sentence. If your voice drops as if you were finished, Smart Turn also ends the turn (it did with a
  computer voice). Record 5 to 8 takes and send all of them privately.
- We run both systems on every take and send back the clip JSON and WAV for your page. Label on the page and in the video:
  **"Simulated pause, recorded by a team member. Example chosen to illustrate."** If Smart Turn cuts off some takes, we say so.

## 3. Two small changes in `demo/`
- Axis text "Median response delay (seconds)" to **"Mean delay after a real ending (seconds)"**. The median would hide every
  ending Smart Turn misses. Same in `demo/README.md`.
- Smart Turn is asked **once**, 0.2 s into the silence, and the turn ends anyway after 3 s of silence (Pipecat's defaults). Please
  use this in the method text. The rule: `docs/decisions/2026-12-26-1201-mattia-scoring-rule.md` on `mattia/pause-finder`.

## 4. What you get from us
`demo-results.json` for **Load evaluator results**, about 15 minutes after the labels arrive, plus the numbers for the video and
Devpost. The main README is ours. PR 1 and our code go to `main` today, so the links in your texts can point to `main`.
