# REST API Idempotency Keys & Token Bucket Rate Limiting — Full Instructor Narration & Production Script

- **Lesson ID:** `api-design-01-rest-idempotency-rate-limiting`
- **Academy Category #46:** Software and solution architecture (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** networking-protocols/02-tls-dns-http2-grpc-deep-dive

## Long Tutorial Spoken Script

### 00:00 Why One Subway Wi-Fi Drop Double-Charges Customers
A customer clicks Pay on your checkout page, your backend processes their card charge, and right before the HTTP 201 confirmation reaches their phone, they ride into an elevator and lose signal! Their mobile app assumes the request failed and automatically retries POST slash charges—charging their card a second time! Meanwhile across the same API gateway, one buggy script loops ten thousand calls per second crashing your database. Today we solve BOTH production reliability bugs cleanly in Python: Idempotency-Keys blocking duplicate charges plus Token Bucket rate limiting emitting HTTP 429.

### 00:55 Why HTTP POST Is NOT Naturally Idempotent
Why can GET, PUT, and DELETE usually retry safely while POST breaks? Reading a resource via GET changes nothing, and DELETE leaves an item deleted on retry. POST slash charges creates a brand-new ledger row on every execution! Whenever latency spikes between your gateway and client, timeouts turn ambiguous: did the payment succeed or never arrive? Sending a unique client-generated UUID inside an Idempotency-Key header lets servers distinguish true network retries from new purchases.

### 01:55 How Token Bucket Rate Limiting Allows Polite Bursts
Before writing code, understand why senior engineers prefer Token Bucket throttling over rigid fixed-window counters! A fixed minute counter fails awkwardly on minute boundaries—letting someone fire one hundred calls at eleven fifty-nine fifty-nine plus another hundred at twelve zero zero zero one! A Token Bucket starts with capacity N tokens and refills steadily at R tokens per second. Normal apps absorb short UI bursts smoothly while sustained floods empty the bucket and hit instant HTTP 429.

### 02:55 Lazy Refill TokenBucket in Pure Python
Look how crisp TokenBucket looks inside rate_limiter_idempotency.py lines nine through twenty-two! Zero background threads needed! Each time allow(now_ts) executes, we compute elapsed time since last_ts, multiply elapsed by refill_per_sec, clamp at max capacity using min, and update last_ts cleanly. If tokens meets or exceeds one point zero, we consume one token and return True! Otherwise we return False cleanly, signaling our API gateway to respond HTTP 429 immediately.

### 03:55 Ordering Idempotency Before Rate Limits & Ledger Writes
Inspect PaymentApiSimulator.charge on lines twenty-nine through forty of rate_limiter_idempotency.py! Notice TWO crucial orderings engineers get wrong in interviews: first, we inspect idempotency_cache BEFORE decrementing rate tokens or inserting ledger charges—replaying cached responses immediately with replayed=True! Only genuinely new keys consume rate-limit capacity and append ledger_charges. Let's run it: idem-abc charges once as tx_1, retry replays tx_1, and ledger length stays one!

### 04:55 Subtle Security Bug: Reusing an Idempotency Key With Different Payload
Wait—what happens if a buggy frontend sends Idempotency-Key abc for fifty dollars first, and five minutes later reuses that exact same key abc for five hundred dollars?! Returning the old fifty-dollar receipt silently fools users into thinking a new purchase processed! Real payment gateways store a SHA-256 request body hash alongside every idempotency key: matching payload replays cleanly, whereas mismatching parameters reject immediately with HTTP 422 Unprocessable Content!

### 05:50 Testing Retries & Cooldown Recovery Automatically
Examine test_rate_limiter_idempotency.py confirming both reliability guarantees cleanly without sleeping real seconds! Test one invokes key 101 twice and asserts both responses yield tx_1 while ledger_charges stays length one. Test two builds capacity two refilling one token per second: requests at 0.0 and 0.1 seconds return HTTP 201, burst k3 at 0.2 seconds returns HTTP 429, and after advancing logical time to 1.5 seconds, token refill recovers and k3 succeeds with HTTP 201!

### 06:45 Scaling From Python Dict to Redis Across Multiple Pods
Think carefully about horizontal scaling! In-memory Python dictionaries protect a single server instance cleanly during testing, yet behind a Kubernetes load balancer sending retry two to Pod B, in-memory dicts miss Pod A's key! Move idempotency keys and token buckets into centralized Redis using atomic SET NX with TTL expiration for locks and Lua scripts for race-free token updates—storing durable transaction receipts inside Postgres inside the same payment transaction!

### 07:40 Shipping Polite 429 Retry-After Headers & Client Jitter
Don't return bare opaque HTTP 429 strings to API callers! Attach clean standard headers—Retry-After telling clients exactly how many seconds until one token refills, X-RateLimit-Remaining, and X-RateLimit-Limit. On client SDKs, NEVER retry HTTP 400 validation bugs; only retry network drops, 429, or 5xx responses using exponential backoff with jitter and the EXACT same Idempotency-Key UUID generated before attempt one!

### 08:05 Rate Limit Algorithms Compared: Token Bucket vs Sliding Window
Should every endpoint pick Token Bucket? Compare the three common rate-limiting algorithms clearly! Fixed Window counters reset once per minute—super cheap in Redis INCR with expire, yet vulnerable to two-times traffic boundary spikes. Sliding Window Logs eliminate boundary spikes accurately while tracking individual timestamps cleanly inside sorted sets. Token Bucket hits the best everyday backend compromise: one counter plus one timestamp tracks steady refill rate plus graceful short UI bursts in constant O of one memory!

### 08:55 Idempotency Cache Expiration (TTL) & In-Flight Locks
Notice two subtle edge cases when building idempotency in real fintech backends! First is Concurrency In-Flight Racing: if two duplicate POST requests arrive three milliseconds apart before attempt one finishes Stripe processing, naive cache reads see a miss on both! Protect key insertion with an immediate atomic IN_PROGRESS lock returning HTTP 409 Conflict if an identical key runs concurrently. Second is TTL Pruning: store idempotency keys for twenty-four to forty-eight hours rather than forever so storage costs stay bounded.

### 09:45 Top API Reliability Interview Questions
Let's recap three crisp backend API interview checks! One: who generates the Idempotency-Key—server or client? Always the client right when the user clicks Pay, because a server cannot tell two identical un-keyed clicks apart after a network drop! Two: should 429 rejected retries increment idempotency state? Never—process idempotency cache hits cleanly BEFORE rate throttling, and never cache failed rate-limit rejections! Three: which header informs clients how long to pause? Standard Retry-After seconds.

### 08:30 Challenge & Production API Checklist
Extend rate_limiter_idempotency.py right now: store a hash of amount_usd alongside each cached entry so reusing an idempotency key with a different charge amount raises HTTP 422, then prove it in test_rate_limiter_idempotency.py! Pair Idempotency-Keys on every money-moving POST route with lazy Token Bucket rate limits, return Retry-After on 429s, and back multi-pod deploys with Redis plus database unique constraints.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: How Stripe Stops Double Charges When Wi-Fi Drops!
**Hook:** Client retries after timeout = accidental DOUBLE payment!
User hits Pay, server charges fifty dollars, Wi-Fi drops before response arrives—and the app retries POST slash charge, billing the customer twice! Fix it with an Idempotency-Key header: client generates a UUID once per checkout click; if the key retries, your server replays tx_1 cleanly from cache with ZERO second charge!

### Short 2: Token Bucket Rate Limiting Explained in 30 Seconds
**Hook:** Why fixed-minute counters fail under burst traffic!
Fixed per-minute API rate limits let callers fire 100 requests at 11:59:59 AND 100 more at 12:00:01—crashing backends with 2x bursts! Use a Token Bucket instead: hold burst capacity N tokens refilling smoothly per second from elapsed time, returning instant HTTP 429 when empty!

### Short 3: Hidden Bug: Reusing an Idempotency Key With Different Amounts!
**Hook:** Caching ONLY the key isn't enough for secure APIs!
Careful implementing Idempotency-Keys! If a buggy client sends Key 123 to charge fifty dollars, then reuses Key 123 later for five hundred dollars, returning the cached receipt silently misleads checkout! Hash the request body cleanly and raise HTTP 422 if the key repeats with changed parameters!

### Short 4: Why In-Memory Rate Limiters Fail Behind Kubernetes Load Balancers
**Hook:** Your Python dict limiter stops working the moment you run 2 pods!
Tested your rate limiter on localhost and shipped two backend containers behind a load balancer? Now requests ping-pong between Pod A and Pod B, doubling allowed burst limits and missing idempotency keys across pods! Move shared buckets and keys to Redis atomic Lua scripts plus Postgres UNIQUE indexes!

### Short 5: Which HTTP Errors Should Clients Actually Retry?
**Hook:** Stop retrying HTTP 400 Bad Request inside your mobile app!
Rule every SDK author needs: NEVER retry HTTP 400 or 422 validation errors—retrying a malformed payload five times just wastes server CPU! Retry ONLY network timeouts, HTTP 503, and HTTP 429 after waiting for Retry-After with jitter—keeping the exact same Idempotency-Key!

### Short 6: GET vs PUT vs POST: Which HTTP Methods Are Idempotent?
**Hook:** Favorite backend API interview question!
Quick REST interview check: calling DELETE /orders/9 twice leaves order 9 deleted cleanly (idempotent!). Calling PUT /orders/9 sets the exact same state cleanly (idempotent!). Calling POST /orders creates two distinct orders every time unless protected with an Idempotency-Key!

### Short 7: Why Idempotency Check MUST Run Before Rate Limiting!
**Hook:** Order matters inside your payment middleware!
Should an API check the idempotency cache BEFORE or AFTER deducting rate-limit tokens? ALWAYS check idempotency FIRST! A network retry isn't abuse—let cached receipts return immediately before touching database charges or locking legitimate callers out!

### Short 8: Always Return Retry-After Headers on HTTP 429 Responses!
**Hook:** Be kind to well-behaved API clients hitting limits!
Returning a bare 429 error tells client apps nothing about when to try again—forcing naive callers to hammer again 100ms later! Add standard Retry-After seconds and X-RateLimit-Remaining headers so SDKs back off cleanly until your Token Bucket refills!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`rate_limiter_idempotency.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 13 (`last_ts: float`):** Sets up the structured data or rule configuration used by the demo.
- **Line 15 (`allow`):** Defines the core reusable function for this practical lab.
- **Line 16 (`elapsed`):** Sets up the structured data or rule configuration used by the demo.
- **Line 17 (`self.tokens`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`self.last_ts`):** Sets up the structured data or rule configuration used by the demo.
- **Line 19 (`if self.tokens >= 1.0:`):** Applies the safety guardrail or business rule check before continuing.
