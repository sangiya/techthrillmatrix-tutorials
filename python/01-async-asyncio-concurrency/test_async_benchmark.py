import asyncio
import time
import unittest
from async_benchmark import run_bounded, run_concurrent, run_sequential


class AsyncBenchmarkTests(unittest.TestCase):
    def test_asyncio_gather_runs_faster_than_sequential(self):
        items = [f"svc-{i}" for i in range(5)]
        t0 = time.perf_counter()
        seq = asyncio.run(run_sequential(items, delay_sec=0.04))
        seq_ms = (time.perf_counter() - t0) * 1000.0

        t1 = time.perf_counter()
        conc = asyncio.run(run_concurrent(items, delay_sec=0.04))
        conc_ms = (time.perf_counter() - t1) * 1000.0

        self.assertEqual(len(seq), 5)
        self.assertEqual(len(conc), 5)
        self.assertLess(conc_ms, seq_ms * 0.65)

    def test_semaphore_bounded_preserves_all_results(self):
        items = [f"svc-{i}" for i in range(6)]
        res = asyncio.run(run_bounded(items, limit=2, delay_sec=0.01))
        self.assertEqual([r["service"] for r in res], items)


if __name__ == "__main__":
    unittest.main()
