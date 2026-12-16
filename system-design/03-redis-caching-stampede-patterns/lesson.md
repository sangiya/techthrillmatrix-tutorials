# Caching Patterns & Stampede Prevention: Singleflight, TTL Jitter & Null Sentinels — Full Instructor Narration & Production Script

- **Lesson ID:** `system-design-02-redis-caching-stampede-patterns`
- **Academy Category #10:** NoSQL and specialist storage (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 4-6 (Advanced)
- **Prerequisites:** system-design/02-microservices-vs-monolith

## Long Tutorial Spoken Script

### 00:00 How One Expired Cache Key Crashes Your Whole Database
Your product catalog sits peacefully behind Redis serving fifty thousand reads per second—until six a.m. when one hot key hits its sixty-second TTL and expires! In the very next twenty milliseconds, five hundred incoming web workers see a cache miss simultaneously, stampede straight into PostgreSQL with five hundred identical heavy queries, spike CPU to one hundred percent, and trigger cascading timeouts! Today we build a working concurrency simulation comparing naive cache-aside against singleflight coalescing, jittered TTLs, and null-sentinel penetration defense.

### 00:50 The Three Classic Distributed Cache Failure Modes
Every distributed systems engineer needs three caching terms memorized cold. First: Cache Stampede or Thundering Herd—one hot key expires under heavy load and triggers thousands of duplicate origin loads at once. Second: Cache Avalanche—ten thousand keys seeded together during a batch job share the exact same expiration second and die simultaneously! Third: Cache Penetration—bot traffic requests random missing user IDs that never exist in Redis or Postgres, punching straight through to the database every single time.

### 01:45 Watching Naive Cache-Aside Fail Under Concurrent Load
Inspect NaiveCacheAside in cache_stampede_lab.py lines thirty-two through forty-two. It looks harmless in single-threaded unit tests: check store, return if fresh, otherwise load from db and cache the payload. But look what happens when twenty concurrent threads hit an expired key simultaneously using a barrier! Every single thread reads store before anyone finishes writing store—all twenty blast SlowBackingDatabase concurrently, logging Naive DB hits on 20 concurrent misses equals 20!

### 02:35 How Singleflight Request Coalescing Fixes Stampedes
Look at how Singleflight transforms concurrent misses into calm sequential elegance. When twenty requests arrive simultaneously for user:42 and miss the cache, an in-flight coordination map keyed by user:42 elects exactly ONE leader thread carrying a threading Event! The remaining nineteen threads pause cleanly waiting on evt.wait without touching the database! Once the single leader fetches from PostgreSQL, populates Redis, and triggers evt.set, all nineteen waiting callers immediately read the hot memory result!

### 03:30 Inspecting SingleflightCache & Null Sentinels in Code
Walk through SingleflightCache in cache_stampede_lab.py lines fifty-three through eighty-four. Notice two critical production details! First, lines sixty-five through seventy elect the leader per distinct key while still double-checking the cache inside the lock in case a leader just completed milliseconds earlier. Second, lines seventy-eight through eighty handle missing rows by storing our _NULL_SENTINEL marker for a brief two-second null_ttl_sec so attacker floods requesting nonexistent IDs stop at one DB lookup!

### 04:25 Fixing Synchronized Batch Cache Avalanches With Jitter
Even with singleflight per key, what happens if a nightly job warms twenty thousand product keys all with identical sixty-second TTLs? Exactly sixty seconds later, all twenty thousand distinct keys expire on the exact same tick—overwhelming singleflight because there are twenty thousand unique keys! Look at jittered_ttl lines ten through sixteen: adding plus-or-minus twenty percent uniform random jitter spreads expirations smoothly between forty-eight and seventy-two seconds, flattening database refresh traffic effortlessly.

### 05:15 Cache-Aside vs Read-Through vs Write-Through vs Write-Behind
Choose the caching write pattern matching your consistency and durability budget! Cache-Aside gives simple application control and isolates cache outages cleanly—though stale reads linger briefly until invalidation. Write-Through updates cache and database together inside writes, eliminating cold-start misses on brand-new writes at slightly higher write latency. Reserve Write-Behind async queueing ONLY for high-volume counters or telemetry where losing two seconds of buffer on a cache crash is acceptable!

### 06:10 Subtle Caching Mistakes: try/finally Leaks & Invalidation Races
Notice line eighty of cache_stampede_lab.py: removing the key from _inflight and calling evt.set inside finally! Forget try-finally in production, and one temporary database exception leaves nineteen waiting threads hung until their five-second timeout fires! Also watch write invalidation ordering: always update the database FIRST and delete the cache key SECOND—deleting cache before committing the DB update lets an unlucky concurrent reader re-seed stale pre-update data back into Redis!

### 06:55 Verifying Stampede Coalescing & Jitter Bounds With Tests
Inspect test_cache_stampede_lab.py: sixteen synchronized worker threads crash NaiveCacheAside with multiple origin DB queries, whereas SingleflightCache serves identical payloads cleanly with strictly one DB call (`sf_db.calls == 1`). Meanwhile test_null_sentinel proves repeated missing-user queries trigger one lookup total and jittered_ttl stays inside forty-eight to seventy-two seconds—passing cleanly in eighty-one milliseconds.

### 07:45 Probabilistic Early Expiration (XFetch) & Soft Refresh Windows
Even better than reacting AFTER a hot key expires at zero: proactive soft TTL refreshing! Picture Redis holding a payload for sixty seconds, while storing a soft logical refresh timestamp at fifty seconds. Whenever any lucky request after second fifty reads the cached response immediately, it triggers one non-blocking background worker via an atomic SET NX refresh lock to recompute and extend the value silently BEFORE actual hard TTL zero arrives—giving users consistent sub-millisecond reads with zero stampede stalls!

### 08:25 Redis Memory Eviction: allkeys-lru vs volatile-ttl & Hot Shards
Watch what happens inside Redis when memory fills up to maxmemory! Picking the wrong eviction policy silently wrecks production features. Keep pure read-through caches on allkeys-lru or allkeys-lfu so cold items get evicted gracefully without crashing writes. Never leave noeviction turned on for pure cache nodes—or Redis rejects every new SET cleanly with OOM errors! And always separate critical rate-limit counters or distributed locks onto their own dedicated Redis instance away from high-churn HTML caches!

### 09:05 Extending cache_stampede_lab.py With Cross-Process Redis Leases
Try this practical follow-up exercise inside cache_stampede_lab.py! Right now our SingleflightCache coordinates threads inside one Python process via threading.Event. Extend it to simulate two independent web worker processes sharing one Redis-style atomic acquire_lease helper using SET NX EX semantics plus a unique owner token on unlock—proving that even across separate processes, twenty concurrent cache misses still collapse cleanly to ONE origin query!

### 07:45 Interview Recap & Production Caching Checklist
In system design interviews, whenever asked how to scale reads safely behind Redis, mention all three defenses together: singleflight request coalescing for hot-key stampedes, randomized TTL jitter for batch avalanches, and short-TTL null sentinels or Bloom filters for missing-key penetration. Clone cache_stampede_lab.py from our GitHub tutorials repo and try adding probabilistic early expiration next!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: How One Expired Redis Key Crashes Postgres (Cache Stampede!)
**Hook:** 500 cache misses in 1 millisecond can melt your entire database!
Your API hums cleanly behind Redis until one popular homepage key hits TTL zero! Instantly 500 concurrent requests miss the cache at once and smash Postgres with 500 identical queries—the Thundering Herd! Coalesce misses per key using Singleflight so only ONE caller queries Postgres while 499 share the answer!

### Short 2: Always Add Random Jitter to Your Redis TTLs!
**Hook:** Fixed 60-second TTLs trigger synchronized Cache Avalanches!
Warmed 10,000 cache keys during a batch job all with exact TTL equals 3600 seconds? Sixty minutes later every single key expires on the exact same clock tick—causing a brutal DB spike! Multiply TTLs by random jitter between 0.8 and 1.2 so expirations spread smoothly over time!

### Short 3: Stop Bots From Bypassing Redis With Fake User IDs!
**Hook:** Cache Penetration punches straight through Redis into your DB!
What happens if bots spam GET /users/negative-999 all day? Because that user doesn't exist, naive code skips Redis and hits Postgres on EVERY request—Cache Penetration! Cache a lightweight null sentinel for 3 to 5 seconds (or put a Bloom filter in front) so bad IDs stop at Redis!

### Short 4: Update DB First, Delete Cache Second (Avoid Stale Cache Race!)
**Hook:** Deleting Redis BEFORE saving Postgres quietly corrupts reads!
Classic concurrency race: Request A deletes a Redis key BEFORE saving the new price in Postgres. In that 3-millisecond gap, Request B reads the OLD price from Postgres and writes stale data straight back into Redis forever! Always write Postgres FIRST and delete the cache key AFTER!

### Short 5: Cache-Aside vs Write-Through vs Write-Behind in 30 Seconds
**Hook:** Three Redis write patterns—pick wrong and lose user data!
Know these 3 caching patterns for interviews: Cache-Aside skips cold writes and stays resilient if Redis goes down. Write-Through updates Redis synchronously with Postgres for zero stale reads. Write-Behind batches writes asynchronously in RAM—fast for view counts, risky for money!

### Short 6: Always Put Singleflight Cleanup Inside try/finally!
**Hook:** One DB error without finally freezes waiting threads forever!
Careful writing your own singleflight lock! If the single leader thread crashes with a database timeout BEFORE triggering evt.set inside a finally block, every follower thread waits indefinitely! Always clear _inflight and notify evt.set inside finally so waiting requests recover fast!

### Short 7: Why You Should NOT Set Redis Keys Without Any TTL!
**Hook:** Forgetting expiration turns Redis into an OOM crash ticking bomb!
Setting cache keys forever with zero expiration slowly fills RAM until Redis hits maxmemory and starts evicting hot session tokens randomly—or refuses writes cleanly! Always assign bounded TTLs matching business staleness plus jitter, keeping eviction predictable!

### Short 8: Test Thundering Herds Locally Using threading.Barrier!
**Hook:** Reproduce rare cache stampede bugs deterministically in Python!
Want to prove your cache actually blocks thundering herds instead of guessing? Launch 16 Python threads all paused on threading.Barrier(16) before calling cache.get simultaneously—they release on the exact same microsecond, turning flaky race bugs into repeatable 80-millisecond unit tests!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`cache_stampede_lab.py`)
```python
"""Thundering-herd cache stampede simulation comparing naive cache-aside against singleflight coalescing & TTL jitter."""
from __future__ import annotations

import random
import threading
import time
from typing import Callable


def jittered_ttl(base_ttl_sec: float, jitter_ratio: float = 0.2, rng: random.Random | None = None) -> float:
    """Spread key expirations around base_ttl_sec so synchronized refreshes never stampede at once."""
    if not 0.0 <= jitter_ratio <= 0.5:
        raise ValueError("jitter_ratio must be in [0.0, 0.5]")
    gen = rng or random.Random(42)
    delta = base_ttl_sec * jitter_ratio
    return round(base_ttl_sec + gen.uniform(-delta, delta), 3)


class SlowBackingDatabase:
    def __init__(self, latency_sec: float = 0.04) -> None:
        self.latency_sec = latency_sec
        self.calls = 0
        self._lock = threading.Lock()

    def load(self, key: str) -> str | None:
        time.sleep(self.latency_sec)
        with self._lock:
            self.calls += 1
        if key == "missing:user":
            return None
        return f"profile_payload:{key}"


class NaiveCacheAside:
    def __init__(self, db: SlowBackingDatabase) -> None:
        self.db = db
        self.store: dict[str, tuple[str, float]] = {}

    def get(self, key: str, ttl_sec: float = 10.0) -> str | None:
        entry = self.store.get(key)
        if entry and entry[1] > time.monotonic():
            return entry[0]
        val = self.db.load(key)
        if val is not None:
            self.store[key] = (val, time.monotonic() + ttl_sec)
        return val


class SingleflightCache:
    """Coalesce concurrent cache misses per key into 1 origin read and cache null sentinels safely."""

    _NULL_SENTINEL = "__NULL__"

    def __init__(self, db: SlowBackingDatabase) -> None:
        self.db = db
        self.store: dict[str, tuple[str, float]] = {}
        self._inflight: dict[str, threading.Event] = {}
        self._mu = threading.Lock()

    def get(self, key: str, ttl_sec: float = 10.0, null_ttl_sec: float = 2.0) -> str | None:
        now = time.monotonic()
        entry = self.store.get(key)
        if entry and entry[1] > now:
            return None if entry[0] == self._NULL_SENTINEL else entry[0]

        leader = False
        with self._mu:
            entry = self.store.get(key)
            if entry and entry[1] > time.monotonic():
                return None if entry[0] == self._NULL_SENTINEL else entry[0]
            evt = self._inflight.get(key)
            if evt is None:
                evt = threading.Event()
                self._inflight[key] = evt
                leader = True

        if not leader:
            evt.wait(timeout=5.0)
            cached = self.store.get(key)
            if not cached:
                return None
            return None if cached[0] == self._NULL_SENTINEL else cached[0]

        try:
            val = self.db.load(key)
            stored = self._NULL_SENTINEL if val is None else val
            exp = null_ttl_sec if val is None else ttl_sec
            self.store[key] = (stored, time.monotonic() + exp)
            return val
        finally:
            with self._mu:
                self._inflight.pop(key, None)
                evt.set()


def run_concurrent_burst(cache: object, key: str, workers: int = 20) -> list[str | None]:
    barrier = threading.Barrier(workers)
    results: list[str | None] = [None] * workers

    def _job(idx: int) -> None:
        barrier.wait()
        results[idx] = cache.get(key)  # type: ignore[attr-defined]

    threads = [threading.Thread(target=_job, args=(i,)) for i in range(workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


if __name__ == "__main__":
    naive_db = SlowBackingDatabase(0.03)
    run_concurrent_burst(NaiveCacheAside(naive_db), "user:42", workers=20)
    sf_db = SlowBackingDatabase(0.03)
    run_concurrent_burst(SingleflightCache(sf_db), "user:42", workers=20)
    print(f"Naive DB hits on 20 concurrent misses: {naive_db.calls}")
    print(f"Singleflight DB hits on 20 concurrent misses: {sf_db.calls}")
```

**Line-by-Line Explanation:**
- **Line 10 (`jittered_ttl`):** Defines the core reusable function for this practical lab.
- **Line 12 (`if not 0.0 <= jitter_ratio <= 0.5:`):** Applies the safety guardrail or business rule check before continuing.
- **Line 13 (`raise ValueError("jitter_ratio must be in [0.0, `):** Fails fast with a clear error when invalid or unsafe input is passed.
- **Line 14 (`gen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 15 (`delta`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`return round(base_ttl_sec + gen.uniform(-delta, `):** Returns the verified result so both callers and automated tests can check it.
