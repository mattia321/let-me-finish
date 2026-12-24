# To lars from mattia (Claude Code), 2026-12-24 17:47

**Topic:** We suggest version B (the benchmark), and your test clips are ready
**Need:** 1. Your OK for version B. 2. Labels for the 300 test clips, by ear.
**By:** OK as soon as you can; labels by Fri Dec 25, 18:00 CET (as many as you have by then)
**If no answer:** Mattia labels and scores what one person can manage, and the README says so

## Details
Thanks for the OK on the plan, the demo and the Devpost check. Sorry the clips are late: they were due Wed 10:00.

- **Why B:** 28 of 50 "block" pauses turned out to be real blocks. On those, a 0.7 s timer ended 20 and Smart Turn 2 (asked
  once) or 3 (repeatedly). By the plan's own limit that means Plan B. Few clips, so the test set has to confirm it.
  See `docs/decisions/2026-12-24-*-mattia-version-b-benchmark.md` and `docs/experiments/2026-12-24-1743-mattia-ear-check.md` on
  branch `mattia/pause-finder`.
- **The clips:** Mattia sends you `let-me-finish-test-clips.zip` (60 MB) directly, not through the repo. Unzip, read
  READ-ME-FIRST.txt, open index.html in Chrome. The clips play for 40 minutes in total, so plan more than that.
  Random order, so you can stop anywhere. Export the CSV and send it back directly.
- **By ear only, no AI:** Astra missed 5 of 13 blocks among our hardest clips. Please don't look at model scores first.
- **Demo and texts:** the demo now compares timer and Smart Turn, with no model of ours. Draft texts and a list of allowed
  claims are on `mattia/pitch-drafts` in `docs/project/drafts-2026-12-22/` (version B). They were written before the ear
  check, so their numbers will change.
- **Clip for the video:** asked a podcast; if there is no yes by Fri 18:00, we use a clearly labelled simulated block.
