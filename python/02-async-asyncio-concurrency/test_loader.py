import asyncio
import time
import unittest
from loader import limited, load_or_stop, one_by_one, together

NAMES = ["Weather", "News", "Prices"]


class LoaderTests(unittest.TestCase):
    def test_same_results(self):
        slow = asyncio.run(one_by_one(NAMES))
        fast = asyncio.run(together(NAMES))
        self.assertEqual(slow, fast)

    def test_together_is_faster(self):
        start = time.perf_counter()
        asyncio.run(together(NAMES))
        self.assertLess(time.perf_counter() - start, 2)

    def test_limit_keeps_the_order(self):
        result = asyncio.run(limited(["A", "B", "C"]))
        self.assertEqual(result, ["A ready", "B ready", "C ready"])

    def test_slow_job_stops(self):
        job = load_or_stop("News", 5, 0.1)
        result = asyncio.run(job)
        self.assertEqual(result, "News is too slow")

    def test_empty_list(self):
        self.assertEqual(asyncio.run(together([])), [])


if __name__ == "__main__":
    unittest.main()
