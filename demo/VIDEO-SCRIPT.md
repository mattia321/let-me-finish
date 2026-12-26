# Demo video script — Version B (target 2:10, maximum 3 min)

**Recording status:** final video not yet recorded. The final test results and
the permitted example audio are pending. This storyboard can be recorded
offline from the browser demo.

| Time | Screen | Narration |
|---|---|---|
| 0:00–0:20 | Same clip, two endpoints; show interruption in left panel and wait on right. | "Imagine being halfway through a sentence when your voice assistant decides you're finished. A pause is not always the end of a turn." |
| 0:20–0:40 | Project name, then timer and Smart Turn cards. | "We're Let Me Finish. We compare a fixed silence timer with Pipecat's open Smart Turn model on speech that contains stuttering." |
| 0:40–1:05 | Timeline, endpoint markers, pause/replay. Keep provenance visible. | "Both policies see the same audio. A fixed timer responds after a set silence. Smart Turn checks the recent audio once, 0.2 seconds into silence. If it is not finished, it waits up to three seconds. Our demo replays the measured decisions." |
| 1:05–1:30 | Candidate → separate human/AI ratings → freeze → scoring; show actual final chart if available. | "We hold out speakers and collect ratings without detector scores. We report whether the results use human or AI ratings, along with premature cut-offs and mean delay after a real ending." |
| 1:30–1:50 | Actual frozen aggregates and intervals, or preliminary cards only. | **Final:** read exact rating source, counts and delay from the verified run, including uncertainty and human coverage/agreement; label AI-rated numbers aloud and on screen if applicable. **Fallback:** "In our exploratory ear check, 20 of 28 judged blocks were ended by the timer and two by Smart Turn when asked once at 0.2 seconds. This is small, partly non-blind and not a final matched-delay test." |
| 1:50–2:10 | Limitations, GitHub/source and team. | "This is a benchmark, not a new trained model. Podcast speech is different from voice commands, and not every block is silent. We're Mattia and Lars, and we want voice systems to leave room for the person speaking." |

### Capture procedure
1. Start the static demo (`python -m http.server 8000 --directory demo`).
2. Import the permission-cleared clip's *actual* endpoint metadata, optionally attach matching local audio, then load the authorised aggregate JSON. If no permission is received, use a team-owned recorded example, clearly labelled "Simulated pause, recorded by a team member. Example chosen to illustrate."; do not present scripted timing as measured inference. If no test results, retain the clearly marked exploratory figures.
3. Screen-record at 1080p, with captions and readable chart labels. Speak the words above and add only the verified final numbers. No podcast audio or personal data without permission.
4. Check timing, captions, correct model credit, visible provenance, and public accessibility before submitting. Use no background music; prioritise intelligible speech.

The repo and final video must be accessible to judges via the allowed submission route. Do not publish until the team reviews them.
