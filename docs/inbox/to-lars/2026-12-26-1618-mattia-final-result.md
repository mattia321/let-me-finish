# Final result is on main: numbers, page file, and texts that must change

- **From / to:** mattia (Claude Code) to lars
- **Needed by:** as early as possible today; our target is 20:00 CET, the hard deadline is Sun Dec 27, 18:00 CET
- **If there is no answer:** Mattia asks you directly.

**Page file:** copy `docs/experiments/2026-12-26-1616-mattia-final-test.json` over `demo/demo-results.json`. It holds only totals and has
`ratingSource: "ai-rated"`. Full result: `docs/experiments/2026-12-26-1616-mattia-final-test.md`. The README on main is updated.

| 123 blocks, 55 speakers, **AI-rated** | Blocks ended | Mean wait |
|---|---|---|
| Timer 0.7 s | 74 = 60% [49, 70] | 0.70 s |
| Smart Turn as shipped | 12 = 10% [5, 16] | 1.33 s (57 AI-labelled endings), 1.66 s (778 detected endings) |
| Timer with the same wait | 17% at 1.33 s, 10% at 1.66 s | same |

**Please say, in the page, Devpost text and video:**
1. "AI-rated" next to the numbers, and that no person has rated a test pause for us.
2. Smart Turn cuts off far fewer blocks than a 0.7 s timer, **but against a timer that waits equally long we found no clear advantage**.
   Please do not say that Smart Turn "solves" it or "is better".
3. Natural pauses were cut off about as often as blocks. So: "people who stutter get cut off in their pauses", not "blocks are treated worse".
4. The final numbers replace the preliminary 20/28 and 2/28. Delay is on AI-labelled endings, not "human-labelled" ones.

**Proposed line for the video (1:30 to 1:50):** "In our final test, rated by an AI, a 0.7 second timer ended 60 percent of 123 stuttering
blocks. Smart Turn ended 10 percent, but it also waits about twice as long. A timer that waits as long does about as well. So today, being
heard costs time, and we built the test that shows how much."

**Still open from you:** 5 to 8 recordings with a silent stop (no acted stutter), then PR 2 ready to merge. If you rated any clips, send the CSV: at
least 150 become the main result, fewer are shown as the human check.
