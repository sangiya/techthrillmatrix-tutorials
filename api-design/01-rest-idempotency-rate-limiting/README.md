# REST API Idempotency Keys & Token Bucket Rate Limiting

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #46:** Software and solution architecture | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`networking-protocols/01-tls-dns-http2-grpc-deep-dive`](../../networking-protocols/01-tls-dns-http2-grpc-deep-dive/README.md)

## Learning Objectives
- Deduplicate network retries safely with Idempotency-Key caching
- Smooth burst traffic cleanly using Token Bucket throttling
- Prove both guarantees automatically with unit tests

## Everyday Intuition (Level 0-2 Beginner Entry)
A customer clicks Pay on your checkout page, your backend processes their card charge, and right before the HTTP 201 confirmation reaches their phone, they ride into an elevator and lose signal! Their mobile app assumes the request failed and automatically retries POST slash charges—charging their card a second time! Meanwhile across the same API gateway, one buggy script loops ten thousand calls per second crashing your database. Today we solve BOTH production reliability bugs cleanly in Python: Idempotency-Keys blocking duplicate charges plus Token Bucket rate limiting emitting HTTP 429.

## Internal Architecture & Flow (Level 3-4)
- **Mobile POST + Key**: Idempotency-Key: idem-abc
- **Server Charges $50**: Stores tx_1 Under Key
- **Wi-Fi Drops Response**: Client Retries Same Key
- **Cached tx_1 Replayed**: Zero Second Charge!
- **Bucket Capacity**: Max Instant Burst Size
- **Refill Rate / sec**: Steady Sustained Quota
- **Consume 1 Token**: Allowed -> 201 Created
- **Bucket Empty**: HTTP 429 Too Many Requests
- **API Pod A / B**: Stateless App Servers
- **Redis Cluster**: Atomic Lua Bucket + Key Lock
- **Postgres Ledger**: UNIQUE idempotency_key
- **Try 1 Locks Key**: Redis SET NX IN_PROGRESS
- **Concurrent Try 2**: Wait / Return 409 In-Progress
- **Try 1 Commits tx_1**: Saves 24h TTL Result Receipt

## When to Use vs. When to Avoid (Trade-off Matrix)
| Status Code | Client Should Retry? | With Same Idempotency-Key? |
| --- | --- | --- |
| HTTP 400 / 422 | NO (Fix client payload) | Generate new key after fix |
| HTTP 429 + Retry-After | YES after waiting + jitter | YES (Reuse exact key) |
| Timeout / 503 | YES with exponential backoff | YES (Prevents double write) |

## Runnable Source Files & Verification Command
- **Source & Tests:** `rate_limiter_idempotency.py`, `test_rate_limiter_idempotency.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python rate_limiter_idempotency.py
Burst rejected: {'status': 429, 'error': 'Too Many Requests - Retry After Cooldown'}
```

## Common Mistakes & Production Fix
### Validate Request Payload Hash Against Stored Key
**Problematic Pattern:**
```text
if key in cache:
    return cache[key]  # Ignores changed amount!
```
**Production-Safe Pattern:**
```text
if key in cache:
    if cache[key].hash != payload_hash:
        raise HTTPException(422, "Key reused with new params")
    return cache[key].response
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `rate_limiter_idempotency.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_rate_limiter_idempotency.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does REST API Idempotency Keys & Token Bucket Rate Limiting fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for REST API Idempotency Keys & Token Bucket Rate Limiting.

## Course Navigation
- **Prerequisites:** [`networking-protocols/01-tls-dns-http2-grpc-deep-dive`](../../networking-protocols/01-tls-dns-http2-grpc-deep-dive/README.md)
- **Next Lesson:** [`system-design/01-microservices-vs-monolith`](../../system-design/01-microservices-vs-monolith/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://www.rfc-editor.org/rfc/rfc9110
- https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/
