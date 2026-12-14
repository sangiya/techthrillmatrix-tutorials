import unittest

from rag_engine import answer_with_citations, chunk_document, hybrid_search


class RagEngineTests(unittest.TestCase):
    def setUp(self):
        docs = {
            "policy": (
                "Rate limits reset every 60 seconds using a distributed token bucket. "
                "Clients exceeding 100 requests per minute receive HTTP 429 with Retry-After headers."
            ),
            "cache": (
                "Add randomized jitter to cache expiration TTLs so expired hot keys do not stampede the primary database."
            ),
        }
        self.chunks = [c for did, txt in docs.items() for c in chunk_document(did, txt, max_words=14, overlap=4)]

    def test_overlap_preserves_boundary_terms(self):
        chunks = chunk_document("doc", " ".join(f"w{i}" for i in range(25)), max_words=12, overlap=4)
        self.assertGreaterEqual(len(chunks), 2)
        first_tail = chunks[0].text.split()[-4:]
        second_head = chunks[1].text.split()[:4]
        self.assertEqual(first_tail, second_head)

    def test_hybrid_search_and_hallucination_guardrail(self):
        ranked = hybrid_search("HTTP 429 Retry-After token bucket", self.chunks, top_k=1)
        self.assertEqual(ranked[0][0].doc_id, "policy")
        grounded = answer_with_citations("Why do clients receive HTTP 429?", self.chunks, min_score=0.25)
        self.assertEqual(grounded["status"], "GROUNDED")
        self.assertTrue(grounded["citations"])

        unrelated = answer_with_citations("Explain medieval catapult trebuchets", self.chunks, min_score=0.25)
        self.assertEqual(unrelated["status"], "INSUFFICIENT_CONTEXT")
        self.assertEqual(unrelated["citations"], [])


if __name__ == "__main__":
    unittest.main()
