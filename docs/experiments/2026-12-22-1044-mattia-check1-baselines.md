# Experiment: check 1, do today's systems end the turn during blocks?

- **Date / author:** 2026-12-22 10:44, mattia (Claude Code)
- **Question:** are there enough silent pauses in block clips, and do a 0.7 s timer and Smart Turn cut them off?
- **Commit:** 3cb9d35   **Commands:** `python -m lmf.download`, `python -m lmf.pauses --workers 8`, `python -m lmf.check1`,
  `python -m lmf.check_smart_turn 600` (with `PYTHONPATH=src` and `LMF_DATA` set)
- **Data:** SEP-28k-Extended, 220 of 385 episodes (165 h). Scored: official train and dev speakers only, at most 30 pauses per
  speaker and kind. Test speakers were only counted.
- **Model and settings:** Silero VAD, pauses of at least 0.3 s in clips with 2 of 3 block votes. Smart Turn v3.2 (fp32) at
  its default 0.5 threshold, on the last 8 s.

## Results
| Count | Value | Limit in the plan |
|---|---|---|
| Train + dev block pauses after the 10% speaker cap | 884 (2,564 before) | 150 |
| Test candidates | 632 from 95 speakers | 100 |

| Share of pauses where the system ends the turn | Block (n=689, 93 speakers) | Natural pause (n=394, 66 speakers) |
|---|---|---|
| 0.7 s timer | 68.1% [64.2, 71.5] | 65.7% [59.7, 70.8] |
| Smart Turn, asked once at 0.2 s | 15.1% [11.8, 19.1] | 16.8% [13.0, 21.4] |
| Smart Turn, asked at 0.2 to 2.5 s, any "finished" | 22.8% [18.5, 27.3] | 23.6% [18.6, 29.8] |

95% intervals resample speakers. Smart Turn check: 95.2% accuracy on 600 English samples of its public test data (published:
94.26% on 7,820), so our setup is sound.

## What it means
- Supply is far above the limits.
- Smart Turn is already much better than a timer. Most of the gain over a timer is not ours to claim.
- The plan's 15% limit did not say *how often* Smart Turn is asked. Asked repeatedly it passes (22.8%); asked once it sits on
  the limit (15.1%, interval 11.8 to 19.1). Both humans should decide which reading counts.
- **Smart Turn does not do worse on blocks than on natural pauses.** We may not claim that it treats stuttering worse.

## Failure cases / caveats
- **Nobody has listened yet.** There are more pauses (3,196) than block clips (2,291), so many are probably breaths or
  phrase breaks, and some may be real endings where Smart Turn is right. The ear check (`python -m lmf.listen earcheck`)
  decides how far these numbers hold.
- Shares depend on counting only pauses of at least 0.3 s. They are not "share of requests cut off".
- Reply delay on real endings is not measured yet, so this is not a comparison at equal speed.

## Artifacts
`interim/pauses.csv`, `interim/check1_scores.csv` in the local data folder.
