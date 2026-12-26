"""Check that our Smart Turn code reproduces its published accuracy (English, v3.2: 94.26 % on 7,820 samples).

Uses English samples from the first shard of the public test data.   python -m lmf.check_smart_turn [N]
"""
import io
import sys

import numpy as np
import pyarrow.compute as pc
import pyarrow.parquet as pq
import soundfile as sf

from .download import fetch
from .paths import DATA, SR
from .smart_turn import SmartTurn

URL = ("https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test/resolve/main/data/"
       "train-00000-of-00010.parquet")


def main(n=600):
    path = DATA / "raw" / "smart-turn-test-00000.parquet"
    if not path.exists():
        fetch(URL, path)
    meta = pq.read_table(path, columns=["language", "endpoint_bool", "dataset"])
    print("languages", pc.value_counts(meta["language"]).to_pylist()[:30])
    t = pq.read_table(path, filters=pc.field("language").isin(["eng", "en", "english", "English"]))
    idx = np.random.default_rng(0).permutation(len(t))[:n]
    st, ok, ys = SmartTurn(), [], []
    for i in idx:
        r = t.slice(int(i), 1).to_pylist()[0]
        x, sr = sf.read(io.BytesIO(r["audio"]["bytes"]), dtype="float32")
        assert sr == SR, sr
        y = r["endpoint_bool"]
        ys.append(y)
        ok.append((st([x])[0] > 0.5) == y)
    print(f"n={len(ok)} accuracy={np.mean(ok):.4f} share finished={np.mean(ys):.2f}")


if __name__ == "__main__":
    main(*map(int, sys.argv[1:]))
