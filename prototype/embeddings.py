"""Load embeddings: Sentence-BERT with HF mirror, or TF-IDF fallback (recorded in results).

Timing is split into model-load vs. inference so latency claims are honest.
"""

from __future__ import annotations

import os

# Set before any huggingface_hub / sentence_transformers import.
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
os.environ.setdefault("HF_HUB_DOWNLOAD_TIMEOUT", "120")

import time
from typing import Literal

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize

MODEL_NAME = "all-MiniLM-L6-v2"
Backend = Literal["sentence_transformers", "tfidf_fallback"]


def _try_sbert(texts: list[str]) -> tuple[np.ndarray, Backend, dict] | None:
    try:
        from sentence_transformers import SentenceTransformer

        t_load = time.perf_counter()
        model = SentenceTransformer(MODEL_NAME)
        load_seconds = time.perf_counter() - t_load

        t_infer = time.perf_counter()
        emb = model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        infer_seconds = time.perf_counter() - t_infer

        meta = {
            "model": MODEL_NAME,
            "model_load_seconds": round(load_seconds, 2),
            "inference_seconds": round(infer_seconds, 2),
            "inference_seconds_per_doc": round(infer_seconds / max(len(texts), 1), 4),
        }
        return np.asarray(emb), "sentence_transformers", meta
    except Exception as exc:  # noqa: BLE001 — collect any hub/network failure
        print(f"[embed] SentenceTransformer unavailable: {exc}")
        return None


def embed_texts(texts: list[str]) -> tuple[np.ndarray, Backend, dict]:
    sbert = _try_sbert(texts)
    if sbert is not None:
        return sbert

    t_infer = time.perf_counter()
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    matrix = vectorizer.fit_transform(texts)
    emb = normalize(matrix, norm="l2", axis=1).toarray()
    infer_seconds = time.perf_counter() - t_infer
    return emb, "tfidf_fallback", {
        "model": "sklearn_tfidf_l2_normalized",
        "model_load_seconds": 0.0,
        "inference_seconds": round(infer_seconds, 2),
        "inference_seconds_per_doc": round(infer_seconds / max(len(texts), 1), 4),
        "note": "SBERT download failed; TF-IDF dense vectors used for prototype connectivity only.",
    }
