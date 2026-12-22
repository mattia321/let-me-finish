# Decision: work plan, own speaker split, new fallback

- **Date / author:** 2026-12-22 10:31, mattia (Claude Code)
- **Agreed by:** Mattia; Lars to confirm
- **Status:** proposed until Lars confirms

## Context
Checks on Dec 22 changed several assumptions in OVERVIEW.md (list in `docs/project/PLAN.md`, section 2).

## Options
1. Keep the overview as written, with Blind Spot as the fallback.
2. The plan in `docs/project/PLAN.md`.

## Decision and why
Option 2. The official training split has only two speakers whose audio still works, so we use our own
speaker-separate split and keep the official test speakers as test. The benchmark is the main result and our model comes on top.
The fallback becomes a benchmark plus a personal timer, because starting Blind Spot on day 3 is too risky.

## Consequences
Two checks with fixed limits: Tue Dec 22, 21:00 and Wed Dec 23, 15:00. The 3 s cap becomes a tuned setting. No podcast audio
on the page or in the video without permission.
