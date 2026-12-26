"""Smart Turn v3.2 (BSD-2-Clause, pipecat-ai) as a baseline: probability that the turn is finished.

Follows the model's own inference code: the last 8 s of 16 kHz audio, zeros in front when shorter.
"""
import numpy as np

from .paths import DATA, SR

URL = "https://huggingface.co/pipecat-ai/smart-turn-v3/resolve/main/smart-turn-v3.2-gpu.onnx"
SECONDS = 8


def last_window(x, seconds=SECONDS, sr=SR):
    n = seconds * sr
    x = x[-n:]
    return np.pad(x, (n - len(x), 0)) if len(x) < n else x


class SmartTurn:
    def __init__(self, threads=4):
        import onnxruntime as ort
        from transformers import WhisperFeatureExtractor

        from .download import fetch
        path = DATA / "models" / URL.rsplit("/", 1)[1]
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            fetch(URL, path)
        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        self.net = ort.InferenceSession(str(path), so, providers=["CPUExecutionProvider"])
        self.mel = WhisperFeatureExtractor(chunk_length=SECONDS)

    def __call__(self, windows):
        """List of 1-D float arrays -> array of P(finished)."""
        out = []
        for x in windows:
            f = self.mel(last_window(x), sampling_rate=SR, return_tensors="np", padding="max_length",
                         max_length=SECONDS * SR, truncation=True, do_normalize=True).input_features
            out.append(float(np.ravel(self.net.run(None, {"input_features": f.astype(np.float32)})[0])[0]))
        return np.array(out)
