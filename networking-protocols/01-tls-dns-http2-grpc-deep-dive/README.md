# DNS TTL, TLS 1.3, HTTP/2 Multiplexing & gRPC Deadlines

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #20:** Networking and protocols | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`linux-shell/01-processes-signals-pipes-debugging`](../../linux-shell/01-processes-signals-pipes-debugging/README.md)

## Learning Objectives
- From Hostname Resolution & 1-RTT Crypto to Head-of-Line Unblocking

## Everyday Intuition (Level 0-2 Beginner Entry)
A single API request feels instantaneous—until a stale DNS TTL breaks failover, repeated TLS handshakes burn 200 milliseconds per microservice call, HTTP/1.1 head-of-line blocking stalls small assets behind a huge JavaScript bundle, or a missing gRPC deadline triggers a cascading retry storm! Today inside protocol_sim.py, we model recursive DNS TTL caching, TLS 1.3 1-RTT ALPN negotiation, HTTP/2 stream multiplexing, and strict hop-by-hop gRPC deadline propagation.

## Internal Architecture & Flow (Level 3-4)
- **1. DNS Resolver & TTL Cache**: Balances zero lookup latency vs fast blue-green failover
- **2. TLS 1.3 (1-RTT + ALPN)**: Verifies SNI/SAN cert + upgrades cleanly to h2
- **3. HTTP/2 Binary Framing**: Interleaves small critical streams concurrently on 1 TCP socket
- **4. gRPC Deadline Budget**: Drops late downstream calls before wasting CPU
- **TLS 1.2 (2-RTT)**: Wait for cipher pick BEFORE sending key share
- **TLS 1.3 (1-RTT)**: ClientHello carries key_share + SNI + ALPN h2
- **SNI != Cert SAN**: Immediate TLS_ALERT_BAD_CERTIFICATE abort
- **L4 TCP Balance (Broken)**: Pins sticky HTTP/2 socket to ONE backend pod forever
- **L7 gRPC Proxy (Envoy/Linkerd)**: Routes EACH RPC stream evenly across all healthy pods
- **gRPC max_connection_age**: Forces periodic DNS refresh + connection rebalance
- **Fresh Client Per Call**: Pays TCP + TLS RTT every single time
- **Pooled Keep-Alive Channel**: 0-RTT reuse over warm TLS 1.3 stream
- **1. One-Way Public TLS**: Browser verifies api.techthrill.dev SAN cert only
- **2. Internal Service mTLS**: Both checkout AND ledger verify SPIFFE workload IDs
- **3. Automated Rotation**: Short-lived 24h certificates renewed silently in memory
- **Tiny 64KB Default Window**: Pauses high-bandwidth WAN streams awaiting WINDOW_UPDATE
- **Tuned Window + BBR**: Saturates trans-oceanic links cleanly without bufferbloat

## When to Use vs. When to Avoid (Trade-off Matrix)
| Protocol | Transport | Best Use Case |
| --- | --- | --- |
| HTTP/1.1 | TCP (seq per conn) | Simple legacy tools; 6-socket browser workaround |
| HTTP/2 | 1 TCP (multiplexed) | Public web APIs, multiplexing, header HPACK compression |
| HTTP/3 (QUIC) | UDP streams + TLS 1.3 | Mobile edges—zero TCP packet-loss HoL blocking |
| gRPC | HTTP/2 + Protobuf | Internal microservices, tight contracts, deadlines |

## Runnable Source Files & Verification Command
- **Source & Tests:** `protocol_sim.py`, `test_protocol_sim.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python protocol_sim.py
dns_t0: ('203.0.113.42', 'recursive_lookup')
dns_t30: ('203.0.113.42', 'cache_hit')
tls_ok: {'version': 'TLSv1.3', 'rtt': '1-RTT', 'alpn': 'h2', 'session_key': 'e769a9e14654c85f'}
```

## Common Mistakes & Production Fix
### HTTP/1.1 Head-of-Line vs HTTP/2 Multiplexing
**Problematic Pattern:**
```text
small_asset_wait_ticks = 7  # Trapped behind 200-unit JS!
```
**Production-Safe Pattern:**
```text
small_asset_wait_ticks = 2  # Critical CSS finishes 3.5x faster!
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `protocol_sim.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_protocol_sim.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does DNS TTL, TLS 1.3, HTTP/2 Multiplexing & gRPC Deadlines fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for DNS TTL, TLS 1.3, HTTP/2 Multiplexing & gRPC Deadlines.

## Course Navigation
- **Prerequisites:** [`linux-shell/01-processes-signals-pipes-debugging`](../../linux-shell/01-processes-signals-pipes-debugging/README.md)
- **Next Lesson:** [`api-design/01-rest-idempotency-rate-limiting`](../../api-design/01-rest-idempotency-rate-limiting/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://www.rfc-editor.org/rfc/rfc8446
- https://www.rfc-editor.org/rfc/rfc9113
- https://grpc.io/docs/what-is-grpc/core-concepts/
