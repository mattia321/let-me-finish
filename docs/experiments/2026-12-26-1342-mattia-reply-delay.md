# Experiment: how long does Smart Turn make people wait after a real ending?

- **Date / author:** 2026-12-26 13:43, mattia (Claude Code)
- **Question:** how often does Smart Turn recognise a real ending at once, and what is its mean reply delay?
- **Commit:** dd13b75   **Commands:** `python -m lmf.diarize`, then `python -m lmf.endings` (`PYTHONPATH=src`, `LMF_DATA` set)
- **Data:** the 80 episodes that contain the test candidates, 58 hours. Endings found by speaker detection
  (pyannote community-1): one person speaks for at least 2 s, then a silence, then another person for at least 2 s; at most 10 per episode,
  chosen at random. Rule written before the run: `docs/decisions/2026-12-26-1201-mattia-scoring-rule.md`.

## Result
778 endings from 78 episodes (median silence before the next person speaks: 0.74 s).
**Smart Turn recognises 372 = 48% [44%, 52%] at 0.2 s** (95% interval, resampling episodes). For the others the time limit decides:

| Time limit | Mean delay |
|---|---|
| 1.0 s | 0.62 s |
| 1.5 s | 0.88 s |
| 2.0 s | 1.14 s |
| **3.0 s (as shipped)** | **1.66 s** |
| 5.0 s | 2.70 s |

## What it means
- Smart Turn's caution has a price: on this speech it misses about half of the real endings, and then the person waits 3 s.
- The fair comparison is therefore a timer of about 1.7 s, not 0.7 s. The final test reports both.
- The 7 hand-labelled endings of the ear check gave the same picture: 4 of 7, mean delay 1.40 s.

## Caveats
- **Nobody listened to these endings.** Speaker detection makes mistakes, and an interruption counts as an ending here.
- Only changes with a silence of at least 0.3 s count, as for all our pauses. Faster changes are not seen.
- Podcast hosts and guests, not commands to an assistant. Smart Turn may do better on short commands.
- The delay is calculated from the rule (0.2 s or the limit), as if nobody else spoke while the system waits.
