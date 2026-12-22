# Claims check for the drafts (2026-12-22)

"Yes" means the repo supports it, not that we re-ran it. Outside facts marked "checked" were checked against their
source on 2026-12-22 and passed on to the agent writing these drafts, which did not open the pages itself.
PA/PB = pitch-options, A/B = devpost, V = video. E1 = [check 1](../../experiments/2026-12-22-1044-mattia-check1-baselines.md),
E2 = [check 2](../../experiments/2026-12-22-2210-mattia-check2-features.md), E3 = [control tests](../../experiments/2026-12-22-2215-mattia-check2-control.md)
(exploratory; on branch `mattia/check2`, commits 26a9fdd and 7e928e6, so its links work only after that branch is merged),
PLAN = [../PLAN.md](../PLAN.md).

Sources:
- LEA: https://arxiv.org/pdf/2302.09044
- MM: https://par.nsf.gov/servlets/purl/10666387
- ST: https://huggingface.co/pipecat-ai/smart-turn-v3/blob/main/benchmarks/smart-turn-v3.2-cpu.md
- OAI: https://developers.openai.com/api/reference/resources/realtime/client-events.md
- PREV: https://pmc.ncbi.nlm.nih.gov/articles/PMC3687212

## Our measurements
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| Timer 68.1% [64.2, 71.5], natural 65.7% [59.7, 70.8] | PB, A, B, V | E1 | Yes, as shares of pauses, with "not listened to" |
| Smart Turn once: 15.1% [11.8, 19.1], natural 16.8% [13.0, 21.4] | PB, A, B, V | E1 | Yes, same condition. Model's answer only, without Pipecat's 3 s rule |
| Smart Turn repeated: 22.8% [18.5, 27.3], natural 23.6% [18.6, 29.8] | B | E1 | Yes |
| 689 pauses / 93 speakers; 394 / 66 | B | E1 | Yes |
| Smart Turn not worse on blocks than on natural pauses | PB, A, B | E1 | Yes. The reverse claim is forbidden |
| Smart Turn far better than a timer | PB, A | E1 | Yes, but reply delay was not compared |
| Our setup: 95.2% on 600 samples | B | E1 | Yes |
| AUC 0.768 vs 0.705, gain +0.064 [+0.032, +0.099], 1,118 pauses | PA, A | E2 | Only with the control value and "candidate endings, not the test set" |
| Control 0.610 | B | E2 | Yes |
| Model adds to silence length: 0.681 to 0.783, +0.102 [+0.050, +0.152] | PA, A, B | E3 test 5 | Yes, with the three caveats below |
| Model beats the silence-only control in every comparison | PA, A, B | E3 tests 3 and 4, E2 | Yes, with the three caveats below |
| Simple numbers alone reach 0.693 without using the speech | PA, A, B | E3 test 1 | Yes, exploratory |
| Matched on show and noise floor: over Smart Turn +0.069 [-0.008, +0.191], over silence length +0.111 [-0.014, +0.229] | PA, A, B | E3 test 4 (389 pairs) | Yes. Say the intervals include zero |
| Three caveats: exploratory tests, no label checked by ear, what the model uses is not known | PA, A, B | E3 | Must stand in the same place as the two positive claims |
| "The model hears how speech stopped" | not used | E3 | **No** |
| "Clearly better than Smart Turn" without the matched result | not used | E3 | **No** |
| Check 2 passes the plan's limit; the control is not met | PA, B | E2 | Yes, both halves together |
| Nobody has listened; no test cut-off rate or delay | PA, B | E1, E2 | True today. Update after the ear check |

## About the project
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| Block labels cover whole 3 s clips | A, B | PLAN 3, OVERVIEW | Yes |
| Many episodes are gone | A, B | PLAN 2 (208 answer plus 12 rate-limited, of 385), E1 (220 used) | Yes |
| SEP-28k is public podcast speech from people who stutter, with annotator block labels | A, B | data/README.md, OVERVIEW | Yes. Dataset link in data/README.md |
| Silero VAD finds silences; Whisper-tiny frozen, last 8 s | A, B, V | E1, E2 | Yes for the checks. Final model: not decided |
| Smart Turn run at default threshold 0.5 | B | E1 | Yes |
| Official test speakers kept apart, never scored | B | E1, E2 | Yes |
| Go or no-go limits written before results | A, B | PLAN 4, decision 2026-12-22 10:31 | Yes. Check 1's limit was ambiguous (once or repeated); Lars has not confirmed |
| Small model passed the limit we had set | B | E2 | Yes |
| Public data, code others can rerun (our difference) | PA, PB, A, B, V | src/lmf, data/README.md | **Not yet.** Needs a public repo and a clean-clone run; dead audio links may block a rebuild |
| Fewer cut-offs at a short delay | PA, A, V | none | Only as an aim. **Not measured** |
| Code is open | V | RULES | **Not yet.** Repo is private |
| Code and drafts written with AI coding agents | A, B | AGENTS, logs | Yes. Check the contest rule on AI tools |
| Demo, live behaviour, "keeps listening", time limit, personal timer | all | PLAN | **No.** Not built |
| "Still listening" / "waited" on screen | V | none yet | Only from real output on the shown clip |
| We ask users or record volunteers | A, B next steps | OUTREACH | As a plan only. Do not say requests were sent |

## Outside claims
| Claim | Where | Source | Publish now? |
|---|---|---|---|
| All authors of the study are at Apple; 2023 | A, B, V, PA | LEA | Yes, checked. Do not name a venue (OVERVIEW says "CHI 2023", not checked) |
| 41 participants, moderate or severe stuttering, none mild | A, B, V, PA | LEA | Yes, checked. Always keep this with the 23.8% |
| 23.8% is the mean share cut off per participant, by a baseline endpointer trained on general speech (threshold set for 3% truncation); 7 of 41 above 50% | A, B, V, PA | LEA | Yes, checked. Never call it Siri or a shipping product |
| Tuned: 4.9% at 1,670 ms, 2.5% at 2,190 ms, 0.8% at 3,100 ms; from 23.8% at 450 ms median delay | A, B, V, PA | LEA | Yes, checked |
| Adaptive endpointing for people who stutter has been proposed | PA, PB, B, V | MM | Yes, checked. Say no more about that paper without reading it |
| Smart Turn v3.2 (CPU): 94.26% on 7,820 English samples | B | ST | Yes, checked |
| Smart Turn uses a Whisper Tiny encoder; BSD 2-clause | A (encoder) | ST | Yes, checked |
| 0.2 s wait is Pipecat's voice-detection default; Pipecat ends the turn after 3 s of silence | B | checked fact, ST cited nearby | Yes. Add a Pipecat documentation link before publishing |
| No published Smart Turn result on stuttered speech | not used | short search | **No.** Not proof that none exists |
| OpenAI Realtime API: silence setting, default 500 ms, next to a mode not based on fixed silence | A, B | OAI | Yes, checked. No claims about Siri or Alexa |
| Some people who stutter have blocks where sound stops; a timer can take that as the end | A, B, V | OVERVIEW | **Needs a source.** LEA may serve; a human should find the passage |
| Under 1% of adults stutter (one survey behind it) | not used | PREV | Checked, but left out: it does not help the pitch |
| Any claim of priority or that few others do this | not used | none | **No** |

## Open human checks
- Open the contest page (automated reading gets HTTP 403): video length, rules on AI tools, deadline, demo needs.
- Decide whether a contest with prizes counts as non-commercial under CC BY-NC 4.0 (labels of SEP-28k and
  SEP-28k-Extended). This is a legal judgement for the team.
- The audio belongs to the podcast owners and is not covered by that licence. Confirm none is in the repo or video
  without permission.

## Placeholders
Every bracketed item is unmeasured or unbuilt: cut-off rates, median delay, gain and interval, block and speaker
counts, cap, final model head, ear check result, how endings were found, settling test result, whether the short-delay aim
was reached, personal timer method, failure cases, links, and "why we care".

The pitch scores are our own estimate and are not for publication.
