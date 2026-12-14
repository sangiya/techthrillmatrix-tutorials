"""REST API Idempotency-Key store and Token Bucket rate limiter engine."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class TokenBucket:
    capacity: int
    refill_per_sec: float
    tokens: float
    last_ts: float = 0.0

    def allow(self, now_ts: float) -> bool:
        elapsed = max(0.0, now_ts - self.last_ts)
        self.tokens = min(float(self.capacity), self.tokens + elapsed * self.refill_per_sec)
        self.last_ts = now_ts
        if self.tokens >= 1.0:
            self.tokens -= 1.0
            return True
        return False


class PaymentApiSimulator:
    def __init__(self, rate_capacity: int = 3, refill_per_sec: float = 1.0):
        self.limiter = TokenBucket(capacity=rate_capacity, refill_per_sec=refill_per_sec, tokens=float(rate_capacity))
        self.idempotency_cache: dict[str, dict[str, Any]] = {}
        self.ledger_charges: list[dict[str, Any]] = []

    def charge(self, amount_usd: int, idempotency_key: str, now_ts: float) -> dict[str, Any]:
        if idempotency_key in self.idempotency_cache:
            cached = dict(self.idempotency_cache[idempotency_key])
            cached["replayed"] = True
            return cached

        if not self.limiter.allow(now_ts):
            return {"status": 429, "error": "Too Many Requests - Retry After Cooldown"}

        tx = {"status": 201, "tx_id": f"tx_{len(self.ledger_charges) + 1}", "amount_usd": amount_usd, "replayed": False}
        self.ledger_charges.append(tx)
        self.idempotency_cache[idempotency_key] = dict(tx)
        return tx


if __name__ == "__main__":
    api = PaymentApiSimulator(rate_capacity=2, refill_per_sec=0.5)
    print("First try:", api.charge(50, "idem-abc", 0.0))
    print("Network retry:", api.charge(50, "idem-abc", 0.2))
    print("Second order:", api.charge(75, "idem-xyz", 0.3))
    print("Burst rejected:", api.charge(99, "idem-999", 0.4))
    print("Total actual charges in ledger:", len(api.ledger_charges))
