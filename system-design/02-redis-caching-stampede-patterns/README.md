# Caching Patterns & Stampede Prevention: Singleflight, TTL Jitter & Null Sentinels

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #10:** NoSQL and specialist storage | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 4-6 (Advanced) | **Prerequisites:** [`system-design/01-microservices-vs-monolith`](../../system-design/01-microservices-vs-monolith/README.md)

## Learning Objectives
- Collapse 20 concurrent cache misses into 1 database query
- Spread batch key expirations cleanly with randomized TTL jitter
- Stop malicious missing-ID floods using null-sentinel caching

## Everyday Intuition (Level 0-2 Beginner Entry)
Your product catalog sits peacefully behind Redis serving fifty thousand reads per second—until six a.m. when one hot key hits its sixty-second TTL and expires! In the very next twenty milliseconds, five hundred incoming web workers see a cache miss simultaneously, stampede straight into PostgreSQL with five hundred identical heavy queries, spike CPU to one hundred percent, and trigger cascading timeouts! Today we build a working concurrency simulation comparing naive cache-aside against singleflight coalescing, jittered TTLs, and null-sentinel penetration defense.

## Internal Architecture & Flow (Level 3-4)
- **Stampede (Hot Key)**: Singleflight Lock / Lease
- **Avalanche (Batch TTL)**: Randomized TTL Jitter
- **Penetration (Missing IDs)**: Short Null Sentinel TTL
- **20 Concurrent Misses**: All Seek user:42
- **Leader Elected**: Creates Per-Key Event
- **19 Followers Wait**: Zero Extra DB Queries
- **1 DB Query + Broadcast**: All 20 Receive Payload
- **Request Sees Soft Expiry**: Returns Warm Cache Value Now
- **Atomic SET NX Refresh Lock**: Elects 1 Background Worker
- **Silent Cache Renewal**: Hard TTL Never Hits Zero

## When to Use vs. When to Avoid (Trade-off Matrix)
| Strategy | Best For | Tradeoff |
| --- | --- | --- |
| Cache-Aside + Singleflight | General API reads | Brief stale window until TTL/delete |
| Write-Through | Read-immediately-after-write | Slightly slower writes (2 hops) |
| Write-Behind (Async) | View counters & metrics | Data loss risk if node crashes |

## Runnable Source Files & Verification Command
- **Source & Tests:** `cache_stampede_lab.py`, `test_cache_stampede_lab.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python cache_stampede_lab.py
Naive DB hits on 20 concurrent misses: 20
```

## Common Mistakes & Production Fix
### Eliminate Cache Avalanches With TTL Jitter
**Problematic Pattern:**
```text
ttl = 60.0 # Synchronized expiry storm every 60s
```
**Production-Safe Pattern:**
```text
ttl = jittered_ttl(60.0, jitter_ratio=0.2) # 48.0s..72.0s spread
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `cache_stampede_lab.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_cache_stampede_lab.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Caching Patterns & Stampede Prevention: Singleflight, TTL Jitter & Null Sentinels fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Caching Patterns & Stampede Prevention: Singleflight, TTL Jitter & Null Sentinels.

## Course Navigation
- **Prerequisites:** [`system-design/01-microservices-vs-monolith`](../../system-design/01-microservices-vs-monolith/README.md)
- **Next Lesson:** [`kafka-streaming/01-event-driven-kafka-dlq-idempotency`](../../kafka-streaming/01-event-driven-kafka-dlq-idempotency/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://redis.io/docs/latest/develop/use/patterns/
- https://redis.io/docs/latest/operate/oss_and_stack/reference/eviction/
