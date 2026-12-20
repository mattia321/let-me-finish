# Decision: build Let Me Finish (fallback: Blind Spot)

- **Date / author:** 2026-12-20 18:15 CET, mattia (Claude Code)
- **Agreed by:** Mattia; Lars to confirm
- **Status:** proposed until Lars confirms

## Context
About 200 ideas were generated and scored before the event (Dec 19). We need one project that fits a track, plays to
our audio/ML skills and can be finished in a week.

## Options
1. Let Me Finish: end-of-turn detection that waits for people who stutter (blind panel 7.53).
2. Before the Water: NYC street-flood nowcasts (7.33; weak rain input, high risk).
3. Blind Spot: privacy check for photos blind people send to AI (7.27; must become target-aware).

## Decision and why
Let Me Finish. It was #1 in a blind panel of three models and the deep Opus review's final pick. It has a real,
documented user problem, a clear baseline and a strong demo moment. Reports: `docs/project/idea-selection/`.

## Consequences
Day 1 is a go/no-go test (STATUS tasks 2-4). If the quick model does not clearly beat the silence-length-only feature
on real pauses, we switch to Blind Spot in its target-aware form and write a new decision file.
