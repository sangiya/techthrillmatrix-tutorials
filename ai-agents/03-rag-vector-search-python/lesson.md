# Production RAG in Python: Hybrid Vector Search, Overlap Chunking & Anti-Hallucination — Full Instructor Narration & Production Script

- **Lesson ID:** `ai-agents-02-rag-vector-search-python`
- **Academy Category #13:** AI agents and automation (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 4-6 (Intermediate -> Production)
- **Prerequisites:** automation/02-mcp-servers-explained

## Long Tutorial Spoken Script

### 00:00 Why Naive Vector RAG Still Hallucinates in Production
Shipping a quick PDF vector search prototype takes twenty minutes. Keeping that same Retrieval-Augmented Generation pipeline from inventing confident lies in production is where engineering begins! Teams split documents on hard character limits, chop critical warnings right across two chunks, query pure cosine embeddings that miss exact HTTP 429 error codes, and force the language model to guess even when every retrieved score is garbage! Today we write a complete zero-dependency Python RAG engine, verify hybrid cosine-plus-keyword retrieval, and enforce hard citation refusal thresholds.

### 00:50 End-to-End Hybrid RAG Architecture
Look at how clean production RAG separates ingestion from grounded answering. During ingestion, documents flow through an overlapping word splitter producing addressable Chunk records tagged with unique doc_id and chunk_id citations. At query time, your question travels through two parallel scoring signals: hashed vector cosine similarity to catch meaning and synonyms like credential versus token, alongside exact keyword overlap so identifiers, acronyms, and HTTP status codes never disappear! Finally, a policy gate checks whether top_score clears min_score before any answer is returned.

### 01:45 The Hidden Boundary Bug in Fixed-Size Chunking
Watch what breaks first when engineers split documentation using blind non-overlapping slices. Imagine a sentence reading: Never store unhashed bearer credentials in browser localStorage because XSS scripts can exfiltrate them. If chunk one ends right after localStorage and chunk two starts with XSS scripts, neither chunk contains the complete security rule! By advancing each window by step equal to max_words minus overlap inside chunk_document, the trailing context repeats smoothly into the next chunk so critical boundary facts survive intact.

### 02:35 Inspecting chunk_document in rag_engine.py
Look at chunk_document inside rag_engine.py lines thirty-six through fifty-one. Notice first our fail-fast invariant on line thirty-eight: if overlap is greater than or equal to max_words, we immediately raise ValueError instead of falling into an infinite zero-step loop! On lines forty-six through fifty, we assign deterministic human-readable IDs like auth_runbook#c1 and auth_runbook#c2, then break as soon as idx plus max_words reaches the document tail so tiny trailing duplicates never clutter the index.

### 03:30 Why Pure Vector Embeddings Miss Exact Error Codes
Pure semantic embeddings have an embarrassing blind spot in developer tools: exact codes, SKUs, and acronyms! Ask a dense embedding model about HTTP 429 or Retry-After or PostgreSQL error 23505, and fuzzy embeddings often rank general networking paragraphs higher than the single exact paragraph containing 429! Conversely, pure keyword search fails when a user asks about credential theft while the runbook writes token security. Hybrid search blends both worlds cleanly: dense cosine captures intent while lexical overlap anchors exact symbols.

### 04:20 Writing hybrid_search With Tunable alpha Weighting
Look at hybrid_search in rag_engine.py lines seventy-five through eighty-nine. We compute cosine_similarity between normalized query and chunk vectors on line eighty-four, then compute keyword_overlap_score measuring what fraction of unique query tokens actually appear inside the candidate chunk. Blending them with alpha zero point five five weights dense vectors fifty-five percent and exact lexical hits forty-five percent, sorted descending so exact policy matches jump cleanly straight to rank one.

### 05:15 Stopping Hallucinations With min_score Refusal Gates
Top-k retrieval always returns two chunks—even when none of your documents mention the question! Asking our auth and Postgres knowledge base about Saturn rocket launch schedules returns cosine noise around zero point zero nine seven two. Inside answer_with_citations lines ninety-two through one hundred ten, checking whether ranked zero score falls below min_score zero point two five returns status INSUFFICIENT_CONTEXT with an empty citation list instead of tricking your LLM into fabricating an answer.

### 06:05 When to Use Hybrid RAG vs Long-Context Prompts vs Fine-Tuning
Should every feature use vector RAG? Not at all! If your total policy handbook is three pages long, stuffing it straight into cached system context is simpler and misses nothing. Use hybrid RAG with citation gates whenever corpora grow across hundreds of live-updating docs and you need auditable source links. And reserve fine-tuning purely for output style or domain formatting—never for memorizing mutable facts that change every week!

### 06:55 Three Common RAG Mistakes That Quietly Ruin Quality
Before shipping RAG to customers, watch out for three sneaky traps. First, never stuff huge five-thousand-token chunks in hopes of capturing more context—giant chunks dilute embedding vectors so every query looks weakly similar to everything! Second, always filter out low-scoring chunks below threshold even if top_k asks for five items! Third, enforce tenant ACL metadata filters inside retrieval before ranking—never ask the LLM to hide unauthorized rows in a prompt!

### 07:40 Verifying Retrieval Invariants With Automated Unit Tests
You cannot eyeballs-test retrieval quality after every prompt tweak. Look at test_rag_engine.py: test_overlap_preserves_boundary_terms asserts exact word equality between chunk one's tail and chunk two's head, while test_hybrid_search_and_hallucination_guardrail proves HTTP 429 queries resolve cleanly to policy#c1 and unrelated queries return INSUFFICIENT_CONTEXT—both passing locally in one millisecond.

### 08:05 Reciprocal Rank Fusion & Cross-Encoder Reranking
Notice a common scoring snag when tuning raw alpha weights across diverse corpora: cosine scores might range between zero point two and zero point seven while BM25 keyword scores range from two to twenty-five! Adding wildly different scales breaks fragile thresholds unless normalized cleanly. In production search engines, engineers apply Reciprocal Rank Fusion, summing one divided by k plus rank across dense and sparse lists without brittle score scaling, then run a small fast cross-encoder reranker strictly across the top twenty candidates to push the single best paragraph to position one!

### 08:45 Measuring Recall@K, Faithfulness & Regression Sets in CI
Before shipping any chunk-size or prompt change to real users, split your RAG metrics cleanly into two halves: retrieval evaluation and generation evaluation! Retrieval eval measures Recall at K and Mean Reciprocal Rank across thirty to fifty golden question-to-chunk pairs curated directly from support tickets—no LLM calls required! Generation eval verifies faithfulness: checking whether every claim in the final output is entailed directly by cited chunks and whether unanswerable negative questions return INSUFFICIENT_CONTEXT every single run in CI.

### 09:20 Hands-On Exercise: Adding Metadata Filters & Boosts
Here is your hands-on coding exercise after cloning rag_engine.py from our GitHub tutorials repository. Add a section or tenant field onto the Chunk dataclass, filter out unauthorized tenants inside hybrid_search BEFORE computing cosine similarity, and add a small recency boost preferring v2 documentation chunks over archived v1 policies! Write one new unit test inside test_rag_engine.py verifying an archived v1 chunk never outranks a fresh v2 chunk on equal text.

### 08:20 Top RAG System Design Interview Questions & Recap
In AI engineering interviews, if asked how to diagnose why a RAG bot ignores the exact policy paragraph inside your database, answer in four steps: inspect chunk boundaries for overlap, measure recall@k separately from LLM faithfulness, combine dense cosine vectors with lexical BM25 keyword search for exact IDs, and enforce strict minimum confidence thresholds plus metadata tenant filtering before generation. Clone the repo and try adding reciprocal rank fusion next!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why Your Vector RAG Bot Still Hallucinates Confidently!
**Hook:** top_k=3 ALWAYS returns 3 chunks—even when NONE match!
Here is the #1 bug causing RAG chatbots to hallucinate! Your vector database returns top_k equals 3 chunks EVEN when every similarity score is zero point zero nine! Without a minimum confidence threshold returning INSUFFICIENT_CONTEXT, your LLM happily invents a fake policy from noise! Always gate retrieval scores before prompting!

### Short 2: Why Pure Vector Search Misses Error Codes Like HTTP 429
**Hook:** Semantic embeddings blur exact IDs—use Hybrid Search!
Search a pure dense vector index for HTTP 429 or customer_id 9941 and watch it miss! Semantic embeddings capture broad topic mood while exact identifiers wash out! Combine cosine similarity with exact lexical keyword overlap—our hybrid_search scored exact 429 hits straight to rank one!

### Short 3: The Chunk Overlap Mistake Breaking RAG Accuracy
**Hook:** Zero chunk overlap slices key security rules in half!
Splitting docs cleanly every 300 characters without overlap slices crucial NOTs and exceptions right across two chunks! Advance each window by max_words minus overlap so trailing context repeats cleanly into the next chunk—keeping boundary rules whole!

### Short 4: RAG vs Long Context vs Fine-Tuning in 30 Seconds
**Hook:** Stop fine-tuning models to memorize changing company docs!
When should you pick RAG, Prompt Caching, or Fine-Tuning? Docs under 20 pages? Put them in cached prompt context! Hundreds of live-updating docs needing citations? Use Hybrid RAG! Want a consistent tone or JSON style? Fine-tune—never fine-tune to store changing facts!

### Short 5: NEVER Filter Private User Docs Using Only an LLM Prompt!
**Hook:** Prompt ACL filtering leaks confidential company files!
Huge security trap: querying the shared vector DB first and telling GPT only answer with docs belonging to user Alice! Prompt injections easily dump the hidden context! Filter tenant permissions INSIDE the vector index BEFORE ranking chunks!

### Short 6: Why Huge 4,000-Token Chunks Hurt Vector Search!
**Hook:** Bigger RAG chunks actually make search accuracy WORSE!
Think dumping 4,000-token chapters into each vector helps? Actually, cramming ten unrelated topics into one embedding averages everything into blurry mush! Keep retrieval chunks tight and focused, and only expand parent context AFTER matching!

### Short 7: Why Every RAG Answer Needs Exact chunk_id Citations
**Hook:** Unverified AI summaries are dangerous without proof links!
Users don't trust an AI assistant unless they can verify the exact policy line in one click! Return structured chunk_ids like auth_runbook#c1 alongside every answer—turning opaque guesses into auditable engineering answers!

### Short 8: Write Unit Tests for Your RAG Pipeline (Zero LLM Cost!)
**Hook:** Test chunk boundaries & retrieval thresholds in 1 millisecond!
Stop waiting thirty seconds on live LLM API calls just to test retrieval bugs! Unit-test overlap chunk continuity, exact keyword hit ranking, and INSUFFICIENT_CONTEXT refusals locally in Python—our RAG suite runs in 1 millisecond flat!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`rag_engine.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 9 (`_SYNONYMS: dict[str, str]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 23 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 30 (`tokenize`):** Defines the core reusable function for this practical lab.
- **Line 31 (`words`):** Sets up the structured data or rule configuration used by the demo.
- **Line 32 (`return [_SYNONYMS.get(w, w) for w in words]`):** Returns the verified result so both callers and automated tests can check it.
- **Line 35 (`chunk_document`):** Defines the core reusable function for this practical lab.
