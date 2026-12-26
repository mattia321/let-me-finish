# Data, models and licenses

Nothing in `data/` except this file is committed. Each person keeps the actual files locally (or on the VPS).
**Fill in the license before the first download.** Verify licenses on the source page; mark unverified ones `?`.

| Name | What for | Source | License | Verified by / date |
|---|---|---|---|---|
| SEP-28k | Real stuttered speech, block labels (3 s clips) | https://github.com/apple/ml-stuttering-events-dataset | Labels CC BY-NC 4.0. **Audio belongs to the podcast owners**: local research use only, never republish | Claude for Mattia, 2026-12-22 (README) |
| SEP-28k-Extended | Speaker names and splits | https://github.com/th-nuernberg/ml-stuttering-events-dataset-extended | CC BY-NC 4.0 | Claude for Mattia, 2026-12-22 (README) |
| LibriSpeech | Not used in the current plan | https://www.openslr.org/12 | CC BY 4.0 | Claude for Mattia, 2026-12-22 (OpenSLR page) |
| FluencyBank / LibriStutter | Dropped: FluencyBank needs a faculty advisor, LibriStutter is synthetic | https://talkbank.org/0share/rules.html | not used | 2026-12-22 |
| Whisper-tiny | Frozen speech encoder (check 2 only) | https://github.com/openai/whisper, https://huggingface.co/openai/whisper-tiny | MIT (GitHub), Apache-2.0 (Hugging Face copy) | Claude for Mattia, 2026-12-22 |
| Silero VAD | Voice activity detection, baseline | https://github.com/snakers4/silero-vad | MIT | Claude for Mattia, 2026-12-22 (repo license) |
| Smart Turn v3.2 | Endpointing baseline | https://github.com/pipecat-ai/smart-turn, https://huggingface.co/pipecat-ai/smart-turn-v3 | BSD-2-Clause | Claude for Mattia, 2026-12-22 (repo license) |
| Smart Turn data v3.2 | One test file, to check our setup against the published accuracy | https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test | CC BY 4.0 | Claude for Mattia, 2026-12-26 (dataset page) |
| pyannote speaker-diarization-community-1 | Finding real turn endings | https://huggingface.co/pyannote/speaker-diarization-community-1 | CC BY 4.0, gated: a person must accept the terms | Mattia accepted the terms, 2026-12-24 |

## Folder layout (local, ignored by git)
```
data/raw/        downloads, untouched
data/interim/    extracted pauses, features
data/test/       the frozen test set (owner only; hash recorded in a decision file)
models/          trained weights
runs/            training and evaluation outputs
```

## Recordings from people who stutter
Not started. Before any recording: a written consent form (added to `docs/`), a decision file, no names in file
names, storage outside the repo, and deletion on request.
