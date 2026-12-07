# OpenTelemetry Traces, Logs, Metrics & Tail Sampling

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #43:** Monitoring, logging and observability | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 4-6 (Intermediate -> Production) | **Prerequisites:** [`kafka-streaming/01-event-driven-kafka-dlq-idempotency`](../../kafka-streaming/01-event-driven-kafka-dlq-idempotency/README.md)

## Learning Objectives
- W3C Traceparent Propagation, Correlated JSON Logs & p95/p99 Percentiles

## Everyday Intuition (Level 0-2 Beginner Entry)
Ten percent head-based tracing saves storage bills—right up until a rare three-in-a-thousand payment timeout vanishes because the gateway flipped a coin BEFORE knowing the request would fail! Meanwhile, grep-hunting logs across eight microservices without a shared trace ID wastes hours during outages. Today inside telemetry_correlator.py, we implement W3C traceparent context propagation, trace-linked structured logs, percentile metrics, and smart tail-based sampling keeping 100% of slow and errored traces!

## Internal Architecture & Flow (Level 3-4)
- **1. W3C traceparent Header**: 00-<32hex trace_id>-<16hex span_id>-01 across every hop
- **2. Latency Percentiles**: Tracks p50 vs p95 vs p99 tail instead of lying averages
- **3. Trace-Linked JSON Logs**: Injects trace_id + span_id into every structured log line
- **4. Tail Sampling Collector**: Inspects full trace outcome first -> keeps 100% errors/slow
- **Edge API Gateway**: Mints 32-hex trace_id + span_A -> calls downstream
- **Payments Service**: Keeps trace_id, sets parent=span_A, mints span_B
- **Unified Trace Tree**: Parent pointers reconstruct full waterfall graph
- **Metrics Labels (Bounded)**: service, method, /orders/{id} template, status_code -> tiny series
- **NEVER in Metric Labels**: user_id, email, full URL path with IDs, trace_id
- **Span Attributes & Logs**: Safe home for user_id, order_id, tenant_id, exception stack
- **SLO Burn Alert**: Pages only when p99 / 5xx eats error budget
- **Metric Exemplar**: Embeds slow trace_id right inside histogram spike
- **Root-Cause Span**: 1 click from Grafana spike -> failing JSON log
- **1. App SDK Hygiene**: Log only safe entity IDs—never raw tokens or passwords
- **2. OTel Collector Redact**: Strips Bearer JWTs, cookies, SSNs centrally before storage
- **3. Safe Trace Retention**: Full debug fidelity without PCI/GDPR exposure
- **Coarse Manual Buckets**: Misses spikes inside wide 100ms-500ms gaps
- **Exponential Native Histograms**: Dynamic fine precision at lower cardinality cost

## When to Use vs. When to Avoid (Trade-off Matrix)
| Signal | Answers | Cardinality Rule |
| --- | --- | --- |
| Metrics (Histograms) | WHEN & HOW BAD (p95 SLO burn) | Low-cardinality tags only |
| Distributed Traces | WHERE latency sits across hops | Tail-sampled; carries user/order IDs |
| Structured JSON Logs | WHY exact failure occurred | Include trace_id + span_id on every line |

## Runnable Source Files & Verification Command
- **Source & Tests:** `telemetry_correlator.py`, `test_telemetry_correlator.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python telemetry_correlator.py
correlated_error_log: {"trace_id": "ecc12f407b0ecf77ec109e5494fd3c0f", "span_id": "78be8051332fac59", "service": "payments-svc", "status": "ERROR", "msg": "stripe timeout"}
```

## Common Mistakes & Production Fix
### Tail Sampling Captures 100% Errors + Slow Tails
**Problematic Pattern:**
```text
keep = random() < 0.10  # Drops 90% of outages at ingress!
```
**Production-Safe Pattern:**
```text
if any_span_error or max_ms >= 200: keep_100_percent()
else: sample_healthy_baseline(0.10)
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `telemetry_correlator.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_telemetry_correlator.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does OpenTelemetry Traces, Logs, Metrics & Tail Sampling fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for OpenTelemetry Traces, Logs, Metrics & Tail Sampling.

## Course Navigation
- **Prerequisites:** [`kafka-streaming/01-event-driven-kafka-dlq-idempotency`](../../kafka-streaming/01-event-driven-kafka-dlq-idempotency/README.md)
- **Next Lesson:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://opentelemetry.io/docs/concepts/signals/
- https://www.w3.org/TR/trace-context/
