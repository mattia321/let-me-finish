# Claims check for the drafts (2026-12-22)

No web access was used, so no outside source was opened. "Yes" means the repo supports it, not that we re-ran it.
PA/PB = pitch-options, A/B = devpost, V = video. E1 = [check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md),
E2 = [check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md), PLAN = [../PLAN.md](../PLAN.md).

## Our measurements
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| Timer 68.1% [64.2, 71.5], natural 65.7% [59.7, 70.8] | PB, A, B, V | E1 | Yes, as shares of pauses, with "not listened to" |
| Smart Turn once: 15.1% [11.8, 19.1], natural 16.8% [13.0, 21.4] | PB, A, B, V | E1 | Yes, same condition |
| Smart Turn repeated: 22.8% [18.5, 27.3], natural 23.6% [18.6, 29.8] | B | E1 | Yes |
| 689 pauses / 93 speakers; 394 / 66 | B | E1 | Yes |
| Smart Turn not worse on blocks than on natural pauses | PB, A, B | E1 | Yes. The reverse claim is forbidden |
| Smart Turn far better than a timer | A, B, V | E1 | Yes, but reply delay was not compared |
| 95.2% on 600 samples; published 94.26% on 7,820 | B | E1 | Ours yes. Published figure: needs a source link |
| AUC 0.768 vs 0.705, gain +0.064 [+0.032, +0.099], 1,118 pauses | PA, A | E2 | Only with the control value and "candidate endings, not the test set" |
| Control 0.610 | PA, A, B | E2 | Yes |
| Gain over silence length unclear within speaker or episode | PA | E2, exploratory | Yes, marked exploratory |
| Check 2 passes the plan's limit; the control is not met | PA, B | E2 | Yes, both halves together |
| Nobody has listened; no test cut-off rate or delay | PA, B | E1, E2 | True today. Update after the ear check |

## About the project
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| Block labels cover whole 3 s clips | A, B | PLAN 3, OVERVIEW | Yes |
| Many episodes are gone | A, B | PLAN 2 (208 answer plus 12 rate-limited, of 385), E1 (220 used) | Yes |
| SEP-28k is public podcast speech from people who stutter, with annotator block labels | A, B | data/README.md, OVERVIEW | Yes. Dataset link in data/README.md |
| Licences: labels and Extended CC BY-NC 4.0; audio belongs to owners, not in repo | A, B | data/README.md, AGENTS 3 | Yes. Check no audio before going public. Whether NC fits a prize contest: needs a human check |
| Silero VAD finds silences; Whisper-tiny frozen, last 8 s | A, B, V | E1, E2 | Yes for the checks. Final model: not decided |
| Smart Turn is Whisper-tiny plus a small classifier; our architecture is not new | A | PLAN 2 | Needs a source link (model page is in data/README.md; nobody quoted it) |
| Smart Turn run as published at threshold 0.5 | B | E1 | Yes |
| Official test speakers kept apart, never scored | B | E1, E2 | Yes |
| Go or no-go limits written before results | A, B | PLAN 4, decision 2026-12-22 10:31 | Yes. Check 1's limit was ambiguous (once or repeated); Lars has not confirmed |
| Small model "passed our first limit" | B | E2 | Yes. It was the second check; say "our limit" if unsure |
| Benchmark "you can rebuild" | B | src/lmf | **Not yet.** Needs a clean-clone run and a public repo; dead links may block a rebuild |
| Code is open | V | RULES | **Not yet.** Repo is private |
| Code and drafts written with AI coding agents | A, B | AGENTS, logs | Yes. Check the Devpost rule on AI tools |
| Demo, live behaviour, "keeps listening", time limit, personal timer | all | PLAN | **No.** Not built |
| "Still listening" / "waited" on screen | V | none yet | Only from real output on the shown clip |
| We ask users or record volunteers | A, B next steps | OUTREACH | As a plan only. Do not say requests were sent |

## Outside claims
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| 23.8% of utterances cut off on average; 7 of 41 over half | A, B, V | PLAN 2, https://arxiv.org/abs/2302.09044 | Linked in repo. A human should read the figures in the paper first |
| The study was by Apple researchers, 2023 | A, B, V | same link | Same. OVERVIEW says "CHI 2023": check the venue before naming it |
| A longer timer helps but raises the wait | A, V | PLAN 1 (0.45 s to 1.7-3.1 s), same paper | General form yes after reading the paper; the numbers are not used |
| Many voice assistants end turns on silence | A, B | OVERVIEW | **Needs a source** |
| Some people who stutter have blocks where sound stops; a timer can take that as the end | A, B, V | OVERVIEW | **Needs a source.** The Apple paper may serve |
| About 1% of adults stutter | not used | PLAN 2 | Unverified. Left out on purpose |
| Few others have built this; we are first | not used | JUDGING | Unverified. Left out on purpose |

## Placeholders
Every bracketed item is unmeasured or unbuilt: cut-off rates, median delay, gain and interval, block and speaker
counts, cap, final model head, ear check result, how endings were found, control outcome, personal timer method,
failure cases, links, and "why we care".

The pitch scores are our own estimate and are not for publication.
