"""Hybrid vector + keyword RAG retrieval with overlap chunking and citation guardrails."""
from __future__ import annotations

from dataclasses import dataclass
import math
import re


_SYNONYMS: dict[str, str] = {
    "latency": "speed",
    "fast": "speed",
    "slow": "latency_issue",
    "timeout": "deadline",
    "retries": "retry",
    "retry": "retry",
    "revoke": "invalidate",
    "revoked": "invalidate",
    "token": "credential",
    "jwt": "credential",
}


@dataclass(frozen=True)
class Chunk:
    doc_id: str
    chunk_id: str
    text: str


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9_]+", text.lower())
    return [_SYNONYMS.get(w, w) for w in words]


def chunk_document(doc_id: str, text: str, max_words: int = 32, overlap: int = 8) -> list[Chunk]:
    """Split text into overlapping word windows so boundary facts never tear in half."""
    if overlap >= max_words:
        raise ValueError("overlap must be smaller than max_words")
    words = text.split()
    if not words:
        return []
    chunks: list[Chunk] = []
    step = max_words - overlap
    idx = 0
    part = 1
    while idx < len(words):
        window = " ".join(words[idx : idx + max_words])
        chunks.append(Chunk(doc_id=doc_id, chunk_id=f"{doc_id}#c{part}", text=window))
        if idx + max_words >= len(words):
            break
        idx += step
        part += 1
    return chunks


def _hashed_vector(tokens: list[str], dims: int = 64) -> list[float]:
    vec = [0.0] * dims
    for tok in tokens:
        bucket = sum(ord(ch) * (i + 1) for i, ch in enumerate(tok)) % dims
        vec[bucket] += 1.0
    norm = math.sqrt(sum(v * v for v in vec))
    return [v / norm for v in vec] if norm > 0 else vec


def cosine_similarity(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def keyword_overlap_score(query_tokens: list[str], doc_tokens: list[str]) -> float:
    if not query_tokens or not doc_tokens:
        return 0.0
    q_set = set(query_tokens)
    d_set = set(doc_tokens)
    return len(q_set & d_set) / len(q_set)


def hybrid_search(
    query: str,
    chunks: list[Chunk],
    top_k: int = 2,
    alpha: float = 0.55,
) -> list[tuple[Chunk, float]]:
    """Combine dense vector cosine similarity with exact lexical overlap."""
    q_tokens = tokenize(query)
    q_vec = _hashed_vector(q_tokens)
    scored: list[tuple[Chunk, float]] = []
    for ch in chunks:
        c_tokens = tokenize(ch.text)
        vec_score = cosine_similarity(q_vec, _hashed_vector(c_tokens))
        lex_score = keyword_overlap_score(q_tokens, c_tokens)
        score = alpha * vec_score + (1.0 - alpha) * lex_score
        scored.append((ch, round(score, 4)))
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:top_k]


def answer_with_citations(
    query: str,
    chunks: list[Chunk],
    min_score: float = 0.25,
) -> dict[str, object]:
    """Refuse to answer cleanly instead of hallucinating when retrieval confidence is low."""
    ranked = hybrid_search(query, chunks, top_k=2)
    if not ranked or ranked[0][1] < min_score:
        return {
            "status": "INSUFFICIENT_CONTEXT",
            "answer": "No verified document matched with sufficient confidence.",
            "citations": [],
            "top_score": ranked[0][1] if ranked else 0.0,
        }
    top_chunks = [c for c, sc in ranked if sc >= min_score]
    return {
        "status": "GROUNDED",
        "answer": " ".join(c.text for c in top_chunks),
        "citations": [c.chunk_id for c in top_chunks],
        "top_score": ranked[0][1],
    }


if __name__ == "__main__":
    docs = {
        "auth_runbook": "Rotate OAuth refresh credentials every 7 days. Never store unhashed bearer credentials in browser localStorage because XSS scripts can exfiltrate them cleanly. Always enable PKCE S256 for public clients.",
        "db_runbook": "PostgreSQL deadlocks occur when two transactions lock rows in opposite orders. Enforce deterministic sorted row locking and short transaction boundaries to keep p99 query speed low.",
    }
    all_chunks = [ch for doc_id, body in docs.items() for ch in chunk_document(doc_id, body, max_words=16, overlap=4)]
    print("Chunks created:", len(all_chunks))
    print("Match:", answer_with_citations("How do we prevent OAuth credential theft in browser localStorage?", all_chunks))
    print("Miss:", answer_with_citations("What is the Saturn launch schedule?", all_chunks))
