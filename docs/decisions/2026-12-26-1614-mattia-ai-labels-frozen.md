# Decision: the AI labels of the test pauses are frozen

- **Date / author:** 2026-12-26 16:14, mattia (Claude Code)
- **Agreed by:** follows `2026-12-26-1201-mattia-scoring-rule.md` and the decision that an AI also rates the test
- **Status:** written before any test pause was scored

## What is frozen
- Label file `interim/astra_test_labels.csv` (300 pauses, `id,label`), SHA-256 `52b24c1bd658f33bec41eaa15b84126d6d6c846a3b4113ce2b37b76d1b16340f`
- Every single vote, `for-astra/answers/votes.csv` (647 votes), SHA-256 `cf37a691dd376e039accdb2d6201b84e70a157ec73a6973aab42e4d0f608341f`

Counts: 59 silent_block, 64 audible_block, 118 natural_pause, 57 real_ending, 2 unusable.

## Who rated
An AI that listens to audio. Mattia calls it Astra 6.3; in its own notes it names itself "OpenAI Codex, GPT-6", exact version not shown. We
write **"AI-rated"** wherever the numbers appear.

## Checks before freezing
- All 300 clips rated once; every final label equals the majority of its votes, or the replayed decision (5 clips).
- Two raters per clip: same label for 258 of 300 (86%); block or not: kappa 0.90 (clips 1 to 150) and 0.86 (151 to 300).
- The first pair of raters stopped answering after clip 150; a fresh pair did the rest. Both halves have nearly the same share of each label.
- The raters are copies of the same model, so their agreement shows that they are consistent, **not that they are right**.
- No human has rated a test pause yet. Human ratings that arrive later are scored on their own, as decided.
