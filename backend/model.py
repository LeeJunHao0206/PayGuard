import hashlib
import os
import re
from functools import lru_cache
from pathlib import Path
from urllib.request import urlopen

import httpx
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "tokenizer.json": "343989712a36cd8b253efeaf8baf6a08b9d2583f78e395e83832e8ee9f8d8ee1",
    "onnx/model_quantized.onnx": "fb134f63a53c22ce070ccaedd3a299b57ed546e71ab391579e418e8d0bd69ee6",
}


def artifact(name, download=False):
    path = ROOT / "models" / Path(name).name
    if download and not path.exists():
        path.parent.mkdir(exist_ok=True)
        url = "https://huggingface.co/Xenova/distilbert-base-cased-distilled-squad/resolve/main/"
        with urlopen(url + name, timeout=100) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != FILES[name]:
            raise RuntimeError("Model revision changed. Review before use.")
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != FILES[name]:
        raise RuntimeError("Model checksum mismatch")
    return str(path)


@lru_cache(maxsize=1)
def load():
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    return Tokenizer.from_file(artifact("tokenizer.json")), ort.InferenceSession(
        artifact("onnx/model_quantized.onnx"), options, providers=["CPUExecutionProvider"])


def extract(text):
    question = "What is the monthly basic salary in SGD?"
    provider = os.getenv("PAYGUARD_PROVIDER", "local")
    if provider not in {"local", "gemini"}:
        raise ValueError("Unknown provider")
    if provider == "gemini":
        model = "gemini-3.1-flash-lite"
        if os.getenv("GEMINI_MODEL", model) != model:
            raise ValueError("Unexpected model override")
        if not re.fullmatch(r"Worker SYN01 works 44 hours per week\. The monthly basic salary is SGD [0-9]{4}\.", text):
            raise ValueError("Synthetic template required")
        response = httpx.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
            json={"contents": [{"parts": [{"text": question + " Return only the number. Data: " + text}]}],
                  "generationConfig": {"temperature": 0, "maxOutputTokens": 128}},
            timeout=20)
        response.raise_for_status()
        candidate = response.json()["candidates"][0]
        parts = candidate["content"]["parts"]
        if candidate.get("finishReason") != "STOP" or len(parts) != 1:
            raise ValueError("Incomplete model answer")
        return model, parts[0]["text"].strip()
    tokenizer, session = load()
    tokens = tokenizer.encode(question, text)
    feed = {"input_ids": np.array([tokens.ids], dtype=np.int64),
            "attention_mask": np.array([tokens.attention_mask], dtype=np.int64)}
    start, end = session.run(None, feed)
    ids = [i for i, seq in enumerate(tokens.sequence_ids) if seq == 1]
    i, j = max(((a, b) for a in ids for b in ids if a <= b <= a + 8),
               key=lambda ij: start[0, ij[0]] + end[0, ij[1]])
    return "DistilBERT · local", text[tokens.offsets[i][0]:tokens.offsets[j][1]]


if __name__ == "__main__":
    for filename in FILES:
        artifact(filename, download=True)
    print(extract("Worker SYN01 works 44 hours per week. The monthly basic salary is SGD 2288."))
