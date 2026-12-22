# Status

Shared file. **Edit only your own rows**, pull right before and push right after (see [../AGENTS.md](../AGENTS.md)).

**Phase:** Day 1: go/no-go test (decides Let Me Finish or the fallback, Blind Spot).
**Deadline:** Sun Dec 27, 12:00 PM ET (18:00 CET). **Our target:** submitted by Sat Dec 26 evening.

## Now
| Person | Working on | Since | Blocked by |
|---|---|---|---|
| Mattia | Audio download, pause finder, timer and Smart Turn baselines (plan: branch `mattia/plan`) | Dec 22 | — |
| Lars | — | — | — |

## Ownership (one owner per area; to be agreed by both, then fill in)
| Area | Paths | Owner |
|---|---|---|
| Data and labelling (incl. the frozen test set) | `data/`, `src/.../data*`, labelling scripts | TBD |
| Model and training | `src/.../model*`, `train*` | TBD |
| Evaluation and baselines | `src/.../eval*`, `docs/experiments/` (own files) | TBD |
| Demo (web page, live mic) | `demo/` | TBD |
| Video, README, Devpost page | `README.md`, `docs/SUBMISSION.md`, `media/` | TBD |
| Dependencies | `requirements.txt` | TBD |

## Tasks
Status: `todo`, `doing`, `done`, `blocked`. Add tasks as new rows; change only rows you own.

| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 1 | Agree the ownership table and who has which machine/GPU | both | todo | |
| 2 | Run the SEP-28k download script; count episodes and block-labelled clips | Mattia | done | 220 of 385 episodes, 2,291 block clips |
| 3 | Measure how often a 0.7 s timeout and Smart Turn cut off real blocks | Mattia | doing | Measured (branch `mattia/pause-finder`); ear check open before check 1, Tue 21:00 |
| 4 | Logistic regression on Whisper-tiny features vs. silence length alone, on real pauses | Mattia | todo | Check 2, Wed 15:00 |
| 5 | Verify the claims listed in OVERVIEW.md (Apple figure, prevalence, licenses) | Mattia | doing | Sources into data/README.md and the README |
| 6 | Decide the training data (real SEP-28k pauses, spliced LibriSpeech, or both) | both | todo | Write a decision file |
| 7 | Decide whether to ask people who stutter to record commands (consent form first) | both | todo | |
| 8 | Decide the demo stack | both | todo | |
