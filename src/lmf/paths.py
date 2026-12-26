"""Where local data lives. Set LMF_DATA to keep it outside the repo; the default is the ignored data/ folder."""
import os
from pathlib import Path

DATA = Path(os.environ.get("LMF_DATA", Path(__file__).resolve().parents[2] / "data"))
LABELS = DATA / "raw" / "labels"
AUDIO = DATA / "raw" / "audio"
INTERIM = DATA / "interim"
# The four SEP-28k shows whose hosts still answered on 2026-12-22.
LIVE_SHOWS = ("HeStutters", "HVSA", "StutterTalk", "WomenWhoStutter")
SR = 16000
