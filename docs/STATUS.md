# Status

Shared file. **Edit only your own rows**, pull right before and push right after (see [../AGENTS.md](../AGENTS.md)).

**Phase:** Day 1: go/no-go test (decides Let Me Finish or the fallback, Blind Spot).
**Deadline:** Sun Dec 27, 12:00 PM ET (18:00 CET). **Our target:** submitted by Sat Dec 26 evening.

## Now
| Person | Working on | Since | Blocked by |
|---|---|---|---|
| Mattia | Code, final test, README and demo are on main; Devpost submission still open | Dec 27 | Judge access, video link and Devpost form need a human |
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
| 3 | Measure how often a 0.7 s timeout and Smart Turn cut off real blocks | Mattia | done | Ear check: 28 of 50 are blocks; timer ends 20, Smart Turn 2 to 3. Points to version B |
| 4 | Logistic regression on Whisper-tiny features vs. silence length alone, on real pauses | Mattia | done | Passes the limit, but the control does not; not used in version B |
| 5 | Verify the claims listed in OVERVIEW.md (Apple figure, prevalence, licenses) | Mattia | done | Sources are in data/README.md and the README; prevalence is not used |
| 6 | Decide the training data (real SEP-28k pauses, spliced LibriSpeech, or both) | both | todo | Write a decision file |
| 7 | Decide whether to ask people who stutter to record commands (consent form first) | both | todo | |
| 8 | Decide the demo stack | both | todo | |
