import random
import unittest

from cache_stampede_lab import (
    NaiveCacheAside,
    SingleflightCache,
    SlowBackingDatabase,
    jittered_ttl,
    run_concurrent_burst,
)


class CacheStampedeTests(unittest.TestCase):
    def test_singleflight_coalesces_stampede_to_one_db_call(self):
        naive_db = SlowBackingDatabase(latency_sec=0.025)
        naive_res = run_concurrent_burst(NaiveCacheAside(naive_db), "hot:product:7", workers=16)
        self.assertGreater(naive_db.calls, 1)

        sf_db = SlowBackingDatabase(latency_sec=0.025)
        sf_res = run_concurrent_burst(SingleflightCache(sf_db), "hot:product:7", workers=16)
        self.assertEqual(sf_db.calls, 1)
        self.assertEqual(sf_res, naive_res)

    def test_null_sentinel_prevents_penetration_and_jitter_spreads_ttls(self):
        db = SlowBackingDatabase(latency_sec=0.01)
        cache = SingleflightCache(db)
        self.assertIsNone(cache.get("missing:user"))
        self.assertIsNone(cache.get("missing:user"))
        self.assertEqual(db.calls, 1)

        rng = random.Random(7)
        ttls = {jittered_ttl(60.0, 0.2, rng) for _ in range(10)}
        self.assertGreater(len(ttls), 5)
        self.assertTrue(all(48.0 <= v <= 72.0 for v in ttls))


if __name__ == "__main__":
    unittest.main()
