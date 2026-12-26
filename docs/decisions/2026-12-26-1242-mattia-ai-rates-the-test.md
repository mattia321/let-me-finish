# Decision: an AI also rates the test pauses

- **Date / author:** 2026-12-26 12:42, mattia (Claude Code)
- **Agreed by:** Mattia (asked for it); Lars to be told
- **Status:** decided before any test label existed and before any test pause was scored. Changes "labels come from people only" in
  `2026-12-24-1747-mattia-version-b-benchmark.md`.

## Why
No human test label had arrived by midday on the submission day.

## Rule
- **Astra 6.3 (an AI that hears audio) rates all 300 pauses.** Two separate raters per clip, a third where they differ. It gets
  neutral file names, the pause times and 16 clips from train and dev speakers with Mattia's ratings. No scores, no dataset labels.
- **People come first.** If Lars rates at least 150 pauses, his ratings are the main result and Astra's are shown next to it.
  Otherwise Astra's are the main result, called **"AI-rated"** wherever the numbers appear. Any human ratings are then scored on their own and
  shown next to it.
- **Check:** agreement between Astra and every human rating is reported, whatever it is. If there is no human rating of test
  pauses at all, we say so in the same place as the result.

## Known weakness
In the ear check the AI missed 5 of 13 blocks among the hardest pauses. If it misses blocks that Smart Turn also takes for an
ending, Smart Turn looks better than it is. AI ratings cannot rule that out; only human ones can.
