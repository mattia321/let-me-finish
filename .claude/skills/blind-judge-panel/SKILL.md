---
name: blind-judge-panel
description: Score the README, Devpost text, pitch or video script against the five ForgeHacks judging criteria with three independent blind judges (opus, sonnet, fable). Use after each milestone, before submitting, or to compare two versions of a text.
---

# Blind judge panel

Why: when we judged ~200 ideas on Dec 19, ranking scores moved by up to ±0.8 between runs, and long, polished
write-ups scored higher until all ideas were rewritten to one template. One judge is noise; three independent,
blind judges are a signal.

## How
`python tools/judge_panel.py README.md` (or several files to compare: `README.md drafts/README-v2.md`).
- Each judge is a separate headless worker; file names are hidden behind random codes and every judge sees its own
  shuffled order.
- Output: `runs/judge/<timestamp>/report.md`: mean per file, per judge, per criterion, plus each judge's weakest point
  and best fix.

## Reading the result
- Trust differences of more than ~0.5 points; smaller ones are noise.
- Fix the **lowest criterion** first; all five are weighted equally.
- When comparing versions, compare texts of similar length; otherwise length wins.
- Judges score the text, not the product. A strong text over a weak demo backfires in real judging.
