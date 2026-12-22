# Video script, 2:00

Check the Devpost length limit first. Rows marked A or B differ; all others are shared. Captions stay on.
Fill every [PLACEHOLDER] before recording.

## Which clip
Use the first one we are allowed to show:
1. A volunteer who stutters, with written consent for this use.
2. A podcast clip, with permission from the show and the speaker.
3. **No real recording:** our own fluent voice with room tone inserted in the middle of a word. We never act out a
   stutter. The caption **"Simulated block: not a real stutter"** stays on screen the whole time the clip plays, and the
   voice says it too (row 0:12).

The screens show what the systems really did on that clip. If ours gets it wrong, we do not swap clips quietly; we
say so or we change the pitch. The reply "Sorry, I didn't catch that" is a mock-up and is captioned as one.

In B without a working personal timer, the right-hand side shows Smart Turn's real output, and rows marked (TIMER) go.

| Time | Picture | Spoken words | Caption |
|---|---|---|---|
| 0:00 | A: split screen, 0.7 s timer left, ours right. B: same, personal timer right. Clip plays. | (only the clip) | Set a timer for... |
| 0:05 | The silence. Left side replies. Right side shows "Still listening". | (silence, then the clip goes on) | Left: reply is a mock-up |
| 0:12 | Clip ends. Right side confirms the timer. | "The left one stopped listening. The right one waited." Case 3 adds: "This block is simulated." | Waited until the sentence ended |
| 0:20 | Simple title card. | "Some people who stutter have blocks: the sound stops for a moment. A silence timer can take that for the end." | A block is not the end |
| 0:32 | Figures with the paper's name. | "In a study by Apple researchers, on average 23.8 percent of utterances were cut off." | Lea et al., 2023 |
| 0:45 | Slider: timer gets longer, every reply gets slower. | "You can wait longer. Then everyone waits longer, every time." | A longer timer has a cost |
| 1:05 A | Diagram: audio, silence found, features, "finished?" score. | "We find the silence, then a small model looks at the sound before it and early in it, and asks: finished?" | Whisper-tiny features, [FINAL MODEL HEAD] |
| 1:05 B | Bar chart from check 1. | "In block pauses, a 0.7 second timer ended the turn 68 percent of the time. Smart Turn, an open detector, 15 percent." | Check 1: pauses in block-labelled clips |
| 1:20 A | Same diagram, comparison systems appear. | "We compare it with a timer and with Smart Turn, an open detector that already does far better than a timer." | Timer, Smart Turn, ours |
| 1:20 B (TIMER) | Pause lengths of one speaker, wait time moving. | "Our timer learns how long your pauses are, and waits to match." | [DEFAULT TIMER AND METHOD] |
| 1:35 A | One large number with its interval. | "On speakers kept for testing, silent blocks cut off: [CUT-OFF RATE, ours], against [CUT-OFF RATE, Smart Turn], at the same reply delay." | [GAIN AND 95% INTERVAL, test set] |
| 1:35 B | One large number with its interval. | "On speakers kept for testing, silent blocks cut off: [CUT-OFF RATE, best system, test set], at [MEDIAN DELAY]." | [95% INTERVAL, test set] |
| 1:48 | List of limits. | "Limits: silent pauses only, podcast speech, and [EAR CHECK RESULT]." | What this does not show |
| 1:55 | Repo and demo links. | "Let Me Finish. The code is open." | [REPO LINK] [DEMO LINK] |

Spoken text is short on purpose. Leave the pauses in; do not speed up the voice.
