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
