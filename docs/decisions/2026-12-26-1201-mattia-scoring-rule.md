# Decision: how the final test is scored

- **Date / author:** 2026-12-26 12:01, mattia (Claude Code)
- **Agreed by:** Mattia's agent, under version B; Lars informed
- **Status:** fixed. No test label had arrived and no test pause had been scored when this was written.

## Rule
- **Timer:** the turn ends after *t* seconds of silence; *t* from 0.3 to 5 s. Headline comparison: 0.7 s.
- **Smart Turn, as shipped in Pipecat:** asked once, 0.2 s into the silence; "finished" if the probability is above 0.5. If it
  says "not finished", the turn ends after 3 s of silence. These are the defaults `VAD_STOP_SECS`, `STOP_SECS` and the
  threshold in `pipecat-ai/pipecat` (read on 2026-12-26). The 3 s limit is also varied from 1 to 5 s for the curve.
- **Model file:** `smart-turn-v3.2-gpu.onnx`, SHA-256 `ab8dc64b88713f90b571c15b714bd1330e6c883cad8763dacf65c9376dc539be`.
- **Cut-off rate:** share of pauses labelled as a block (silent or audible) that the system ends. Silent blocks and natural
  pauses are shown next to it. `unusable` is left out.
- **Reply delay:** *mean* wait on pauses labelled `real_ending`. The median would hide every ending Smart Turn misses.
- **Fair comparison:** Smart Turn as shipped against a timer with the same mean delay, not only against 0.7 s.
- **Intervals:** 95%, resampling speakers; if the exact binomial interval is wider, that one. For the
  difference between two systems: speakers only. The interval at equal delay leaves out the uncertainty of the delay itself.
- **Labels:** Lars's labels count. Mattia's separate labels only measure agreement. If fewer than 300 are done, we use those:
  the page shows the pauses in random order. We report how many.
- **Once:** the label file's hash goes into a decision file, then `python -m lmf.final_test score` runs once. The script
  refuses without the hash and refuses a second run.

## Rehearsal
The same code on the 50 ear-check pauses (train and dev speakers) gives the known counts: timer 20 of 28, Smart Turn 2 of 28.
It is a check of the code, not a new result.

## Second estimate of the delay (added 12:10, also before any test label or score)
Few test pauses will be real endings. `lmf.endings` therefore also finds endings by speaker detection: one person speaks at
least 2 s, then silence, then another person at least 2 s; test episodes only, at most 10 per episode, intervals over episodes.
The hand-labelled endings stay the main number; this one is shown next to it, whatever it says.
