# Video script, 2:00

Check the Devpost length limit before recording. Rows marked A or B differ; all others are shared. Captions stay on.
Fill every [PLACEHOLDER] before recording.

## Which clip
Use the highest one on this list that we are allowed to show:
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
| 0:32 | Figure with the paper's name. | "Apple researchers studied 41 people with moderate or severe stuttering. A baseline system cut off, on average, 23.8 percent of what each person said." | Lea et al., 2023. Baseline trained on general speech |
| 0:45 | Two pairs of numbers: cut-offs and median wait, before and after. | "They tuned it for stuttering. Cut-offs fell to 4.9 percent. The median wait grew from under half a second to 1.7 seconds." | 23.8% at 450 ms, 4.9% at 1,670 ms (Lea et al.) |
| 1:05 A | Diagram: audio, silence found, features, "finished?" score. | "We find the silence, then a small model takes the sound before it and early in it, and asks: finished? We do not yet know what it picks up there." | Whisper-tiny features, [FINAL MODEL HEAD] |
| 1:05 B | Bar chart from check 1. | "We measured open tools on public speech. In block pauses, a 0.7 second timer ended the turn 68 percent of the time. Smart Turn, 15 percent." | Check 1: pauses in block-labelled clips. Code you can rerun |
| 1:20 A | Same diagram, comparison systems appear. | "Our aim: fewer cut-offs while the wait stays short. We compare with a timer and with Smart Turn, an open detector." | Timer, Smart Turn, ours. Public data |
| 1:20 B (TIMER) | Pause lengths of one speaker, wait time moving. Without the timer, hold the 1:05 chart. | "Adapting the wait to the speaker has been proposed before. We test a simple version." | Musthafa and Mahapatra, 2025. [DEFAULT TIMER AND METHOD] |
| 1:35 A | One large number with its interval. | "On speakers kept for testing, silent blocks cut off: [CUT-OFF RATE, ours], against [CUT-OFF RATE, Smart Turn], at the same reply delay." | [GAIN AND 95% INTERVAL, test set] |
| 1:35 B | One large number with its interval. | "On speakers kept for testing, silent blocks cut off: [CUT-OFF RATE, best system, test set], at [MEDIAN DELAY]." | [95% INTERVAL, test set] |
| 1:48 | List of limits. | "Limits: silent pauses only, podcast speech, and [EAR CHECK RESULT]." | What this does not show |
| 1:55 | Repo and demo links. | "Let Me Finish. The code is open." | [REPO LINK] [DEMO LINK] |

Spoken text is short on purpose. Leave the pauses in; do not speed up the voice.
