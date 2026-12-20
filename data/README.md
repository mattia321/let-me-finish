# Data, models and licenses

Nothing in `data/` except this file is committed. Each person keeps the actual files locally (or on the VPS).
**Fill in the license before the first download.** Verify licenses on the source page; mark unverified ones `?`.

| Name | What for | Source | License | Verified by / date |
|---|---|---|---|---|
| SEP-28k | Real stuttered speech, block labels (3 s clips) | https://github.com/apple/ml-stuttering-events-dataset | ? (possibly CC BY-NC) | |
| SEP-28k-Extended | Speaker-exclusive splits | https://github.com/th-nuernberg/ml-stuttering-events-dataset-extended | ? | |
| LibriSpeech | Fluent speech, pause and end-of-utterance labels | https://www.openslr.org/12 | CC BY 4.0 (check) | |
| FluencyBank / LibriStutter | Possible second test source | TalkBank / ? | ? | |
| Whisper-tiny | Frozen speech encoder | https://github.com/openai/whisper | MIT (check) | |
| Silero VAD | Voice activity detection, baseline | https://github.com/snakers4/silero-vad | MIT (check) | |
| Smart Turn | Endpointing baseline | ? | ? | |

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
