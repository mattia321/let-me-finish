# Demo video script — Version B (target 2:10, maximum 3 min)

**Recording status:** final video not yet recorded. The final AI-rated test results are available; the permitted example audio is pending. This storyboard can be recorded
offline from the browser demo.

| Time | Screen | Narration |
|---|---|---|
| 0:00–0:20 | Same clip, two endpoints; show interruption in left panel and wait on right. | "Imagine being halfway through a sentence when your voice assistant decides you're finished. A pause is not always the end of a turn." |
| 0:20–0:40 | Project name, then timer and Smart Turn cards. | "We're Let Me Finish. We compare a fixed silence timer with Pipecat's open Smart Turn model on speech that contains stuttering." |
| 0:40–1:05 | Timeline, endpoint markers, pause/replay. Keep provenance visible. | "Both policies see the same audio. A fixed timer responds after a set silence. Smart Turn checks the recent audio once, 0.2 seconds into silence. If it is not finished, it waits up to three seconds. Our demo can replay measured decisions from an imported clip; the built-in preview is illustrative." |
| 1:05–1:30 | Candidate → AI ratings → freeze → scoring; show final chart. | "We held out speakers and froze AI-generated labels before scoring. We tested 300 pauses. No person rated a test pause for us; AI ratings are not ground truth." |
| 1:30–1:50 | Final AI-rated cards and chart, with equal-wait caveat visible. | "In our final test, rated by an AI, a 0.7 second timer ended 60 percent of 123 stuttering blocks. Smart Turn ended 10 percent, but waits about twice as long. A timer that waits as long does about as well. We built the test that shows the cost of waiting." |
| 1:50–2:10 | Limitations, GitHub/source and team. | "This is a benchmark, not a new trained model. The AI missed some hard blocks in our ear check. Podcast speech differs from voice commands, and not every block is silent. We're Mattia and Lars, and we want voice systems to leave room for the person speaking." |

### Capture procedure
1. Start the static demo (`python -m http.server 8000 --directory demo`).
2. Import the permission-cleared clip's *actual* endpoint metadata, optionally attach matching local audio, the final aggregate JSON loads automatically. If no permission is received, use a team-owned recorded example, clearly labelled "Simulated pause, recorded by a team member. Example chosen to illustrate."; do not present scripted timing as measured inference. If no approved audio is available, retain the clearly marked silent scripted preview; never claim it is measured inference.
3. Screen-record at 1080p, with captions and readable chart labels. Speak the words above and add only the verified final numbers. No podcast audio or personal data without permission.
4. Check timing, captions, correct model credit, visible provenance, and public accessibility before submitting. Use no background music; prioritise intelligible speech.

The repo and final video must be accessible to judges via the allowed submission route. Do not publish until the team reviews them.
