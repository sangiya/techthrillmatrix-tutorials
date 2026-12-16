# OpenTelemetry Traces, Logs, Metrics & Tail Sampling — Full Instructor Narration & Production Script

- **Lesson ID:** `observability-01-opentelemetry-traces-logs-metrics`
- **Academy Category #43:** Monitoring, logging and observability (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 4-6 (Intermediate -> Production)
- **Prerequisites:** kafka-streaming/02-event-driven-kafka-dlq-idempotency

## Long Tutorial Spoken Script

### 00:00 Why Random Head Sampling Drops the Exact Bug You Need to Debug
Ten percent head-based tracing saves storage bills—right up until a rare three-in-a-thousand payment timeout vanishes because the gateway flipped a coin BEFORE knowing the request would fail! Meanwhile, grep-hunting logs across eight microservices without a shared trace ID wastes hours during outages. Today inside telemetry_correlator.py, we implement W3C traceparent context propagation, trace-linked structured logs, percentile metrics, and smart tail-based sampling keeping 100% of slow and errored traces!

### 00:50 The Three Pillars Unified by Shared Context (Traces, Logs, Metrics)
Great observability connects metrics, logs, and traces through ONE common thread: trace context! Metrics like p95 latency histograms alert you cheaply WHEN checkout slows down. Spans trace WHERE across api-gateway, inventory-svc, and payments-svc those milliseconds vanished. Structured JSON logs stamped automatically with the exact same trace_id and span_id explain WHY—displaying stack traces and timeout codes inside one click.

### 01:44 Decoding W3C traceparent Headers Across Microservice Hops
Never invent custom X-Request-ID formats when W3C traceparent is an open standard across Envoy, browsers, Python, Go, and Java! Look at its four hyphenated parts: version zero-zero, thirty-two lowercase hex characters identifying the global user request trace_id, sixteen hex characters naming the immediate caller span_id, and two flag bits controlling sampling. Every downstream service preserves trace_id unchanged while generating its own fresh span_id pointing parent_span_id back upstream.

### 02:38 Parsing W3C Headers & Linking Structured Logs in Python
Inspect TelemetryCollector inside telemetry_correlator.py. When parse_traceparent receives a request header, it validates strict W3C length bounds (thirty-two hex for trace_id, sixteen hex for parent span_id), creates a fresh Span with child span_id, and attaches both trace_id and span_id inside every structured JSON log dict. Running our demo prints the exact correlated JSON error log linking gateway, payments-svc, stripe timeout, and trace ID!

### 03:35 Head Sampling vs Tail Sampling: Never Lose Another Error Trace
Compare classic head-based sampling with collector-level tail sampling. Head sampling decides at zero milliseconds on the gateway whether to keep a trace—meaning a ten percent rate drops NINETY PERCENT of outages blindly! Tail sampling buffers spans briefly inside an OpenTelemetry Collector indexed by trace_id until the request settles. If ANY span throws an error OR exceeds your two-hundred-millisecond slow budget, 100 percent of that trace ships to storage, while healthy noise downsamples cleanly!

### 04:30 Computing p50 vs p95 Latency & Running Tail Sampling
Look at TelemetryCollector.tail_sample and percentile. Notice how ten simulated requests produce a crisp p50 of just twenty-two milliseconds while p95 spikes up to two hundred forty-five milliseconds because of two outlier requests! Average latency would hide that pain cleanly—percentiles expose tail pain immediately. And tail_sample inspects all ten buffered traces, retaining one hundred percent of error and slow traces plus twenty percent of fast healthy health-checks, dropping six redundant healthy traces!

### 05:26 The High-Cardinality Metric Explosion That Bankrupts Prom/OTel Bills
Before instrumenting every endpoint, watch out for the number-one observability bill killer: high-cardinality metric labels! Putting user_id, order_id, or raw IP addresses into Prometheus/OTel metric tags explodes active time-series cardinality from dozens to millions—crashing collectors with OOM errors! Keep metric labels strictly low-cardinality like route template, HTTP status class, and region, while placing high-cardinality IDs strictly inside traces and structured logs.

### 06:18 Proving Context Propagation & Zero-Error-Drop Sampling
Inspect test_telemetry_correlator.py verifying telemetry plumbing automatically. First, test_w3c_traceparent_propagation asserts that child spans inherit the identical 32-char trace_id while chaining parent_span_id accurately to the gateway's span_id. Second, test_tail_sampling_keeps_100_percent_of_errors_and_slow_traces feeds one jwt_expired error trace, one slow 280-millisecond query, and nine healthy checks—proving zero dropped errors and higher p95 than p50 across 2 passing tests.

### 07:05 SRE Signal Decision Matrix: Metrics vs Traces vs Structured Logs
Use this SRE triage matrix when incidents page your on-call engineer. Reach for Metrics and red-golden dashboards (rate, errors, duration) first to trigger fast SLO burn alerts on cheap aggregated series. Open Distributed Traces next to pinpoint WHICH downstream dependency or retry loop owns that slow tail. Query Trace-Linked JSON Logs last to inspect exact parameters and stack frames scoped strictly to that failing trace_id.

### 07:55 Top Observability & SRE System Design Questions
Three classic SRE interview questions to nail cleanly. Question one: why compute tail sampling using trace-ID hashing inside collector tiers? Because multiple spans for ONE request arrive at different seconds and must route deterministically to the same collector instance! Question two: why do averages hide production pain? If 99 queries take 5ms and 1 times out at 5 seconds, average looks fine while checkout fails! Question three: why use normalized route patterns instead of raw paths in metrics? To prevent unbounded series explosions.

### 08:42 Alerting on SLO Error Budgets Instead of Noisy CPU Spikes
Great SRE teams cut alert fatigue in half by alerting on user-facing Error Budget burn instead of raw pod CPU spikes! High CPU with sub-fifty-millisecond p99 means autoscaling is working cleanly; rising error rates or SLO latency breaches require human attention immediately. Add OTel exemplars linking Prometheus p99 spikes directly to live trace IDs so one dashboard click jumps straight to the slowest failing span.

### 08:52 Scrubbing PII, JWT Tokens & Card Numbers Inside OTel Collectors
Wait before shipping raw HTTP headers and exception params into third-party tracing dashboards! Forgotten Authorization Bearer tokens, session cookies, or customer emails sitting inside span attributes turn your observability UI into a compliance liability! Configure OpenTelemetry Collector transform/redaction processors centrally BEFORE export so sensitive keys mask automatically at one chokepoint even if a developer accidentally logs request headers locally.

### 09:18 Why Async Queues & Thread Pools Drop Trace Context Silently
Ever spotted broken orphan traces inside production APM diagrams? Whenever Python spawns background threads via ThreadPoolExecutor OR pushes jobs into Kafka or Celery, in-memory ContextVar trace state does NOT travel automatically across thread boundaries or message queues! Capture current traceparent headers explicitly into message headers on enqueue, then re-attach extracted context inside worker threads immediately.

### 09:42 Native Exponential Histograms vs Fixed Latency Bucket Guesswork
Finally, beware fixed metric histogram bucket guesswork like ten, fifty, one hundred, and five hundred milliseconds! If all your checkouts cluster between two hundred and four hundred milliseconds, coarse buckets blur p95 wildly! OpenTelemetry exponential native histograms adjust bucket resolution dynamically with minimal series overhead, giving accurate p95 and p99 numbers across fast cache hits AND slow cold queries.

### 09:20 Hands-On Telemetry Challenge & SRE Checklist
Extend telemetry_correlator.py inside the tutorials repo as your hands-on challenge: add p99 calculation alongside a structured trace waterfall printer showing parent-to-child indentation and percentage of total request duration owned by each microservice hop, verified with a new test! Standardize on W3C traceparent, correlate logs by trace_id, adopt tail sampling, guard metric cardinality, and subscribe to TechThrillMatrix for more SRE architecture tutorials.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why 10% Head Sampling Always Drops the Crash You Wanted!
**Hook:** Why did that 500 error trace disappear from Jaeger or Tempo?
With head-based 10% sampling, your API gateway decides at zero milliseconds BEFORE knowing if payments will fail—blindly discarding 90% of outages! Move sampling to the OTel Collector using tail sampling to keep 100% of errors and slow traces.

### Short 2: The One Metric Mistake That Crashes Prometheus With OOM!
**Hook:** Never put user_id or raw URLs inside Prometheus metric labels!
Every unique combination of metric label values creates a brand new time-series in RAM! Putting user_id or un-templated /orders/98412 paths into labels blows cardinality to millions and crashes your collector. Keep high-cardinality IDs strictly inside traces and logs!

### Short 3: Stop Grepping Logs Blindly: Stamp W3C traceparent Everywhere!
**Hook:** Jumping across 6 microservice log consoles during an incident?
Propagate W3C traceparent headers across HTTP and Kafka hops and stamp trace_id plus span_id onto every structured JSON log! One trace_id search surfaces every log, DB query, and timeout across the whole distributed call instantly.

### Short 4: Why Average Latency Metrics Lie to Your Engineering Team!
**Hook:** Your average API latency says 22ms—so why are users complaining?
If 95 requests finish in 15ms and 5 lock or timeout at 4 seconds, your average stays deceptive while real checkouts stall! Track p95 and p99 latency histograms instead of averages—that is where user pain lives.

### Short 5: What Do Those 4 Numbers Inside W3C traceparent Mean?
**Hook:** Ever inspected 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01?
Every HTTP framework speaks W3C traceparent! Section 00 is version; the 32-hex block is the global trace_id shared across ALL microservices; the 16-hex block is the immediate parent span_id; and 01 signals active recording.

### Short 6: Why Distributed Tail Sampling Requires Consistent Trace Hashing!
**Hook:** Spans from one trace hitting 3 different OTel Collector pods?
For tail sampling to see errors in microservice C after gateway A finishes, EVERY span sharing a trace_id must land on the SAME OTel Collector instance! Use OpenTelemetry's load-balancing exporter keyed by trace_id before your tail-sampling tier.

### Short 7: Stop Waking Up at 3 AM for Harmless CPU Spikes!
**Hook:** Your CPU crossed 80% again—but zero requests actually slowed down?
Page engineers on SLO burn rate—5xx errors and p99 latency breaches impacting real users—never raw pod CPU! High CPU while latency stays green means healthy utilization; turn CPU alerts into dashboards and page strictly on SLO pain.

### Short 8: Jump Straight From a Latency Graph to the Failing Trace in 1 Click!
**Hook:** Wish Grafana spikes linked right to the exact slow request?
Emit OpenTelemetry exemplars alongside Prometheus histograms! An exemplar attaches one real trace_id directly onto each histogram spike bucket—so clicking any p99 peak jumps one hop into the exact slow waterfall trace.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`telemetry_correlator.py`)
```python
"""OpenTelemetry-Style W3C Traceparent Propagation, Histogram Metrics & Tail Sampling.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import json
import math
import secrets


@dataclass
class Span:
    trace_id: str
    span_id: str
    parent_span_id: str | None
    service: str
    operation: str
    duration_ms: float
    status: str = "OK"
    logs: list[dict] = field(default_factory=list)


def new_traceparent() -> str:
    trace_id = secrets.token_hex(16)
    span_id = secrets.token_hex(8)
    return f"00-{trace_id}-{span_id}-01"


def parse_traceparent(header: str) -> tuple[str, str]:
    parts = header.strip().split("-")
    if len(parts) != 4 or len(parts[1]) != 32 or len(parts[2]) != 16:
        raise ValueError(f"Invalid W3C traceparent header: {header}")
    return parts[1], parts[2]


class TelemetryCollector:
    def __init__(self, slow_threshold_ms: float = 200.0, healthy_sample_rate: float = 0.1) -> None:
        self.slow_threshold_ms = slow_threshold_ms
        self.healthy_sample_rate = healthy_sample_rate
        self._spans_by_trace: dict[str, list[Span]] = {}
        self.latencies_ms: list[float] = []

    def record_span(self, traceparent: str, service: str, operation: str, duration_ms: float, status: str = "OK", msg: str = "") -> Span:
        trace_id, parent_id = parse_traceparent(traceparent)
        span = Span(
            trace_id=trace_id,
            span_id=secrets.token_hex(8),
            parent_span_id=parent_id,
            service=service,
            operation=operation,
            duration_ms=duration_ms,
            status=status,
        )
        if msg:
            span.logs.append({"trace_id": trace_id, "span_id": span.span_id, "service": service, "status": status, "msg": msg})
        self._spans_by_trace.setdefault(trace_id, []).append(span)
        self.latencies_ms.append(duration_ms)
        return span

    def child_header(self, span: Span) -> str:
        return f"00-{span.trace_id}-{span.span_id}-01"

    def percentile(self, p: float) -> float:
        if not self.latencies_ms:
            return 0.0
        ordered = sorted(self.latencies_ms)
        idx = min(len(ordered) - 1, max(0, math.ceil(p * len(ordered)) - 1))
        return ordered[idx]

    def tail_sample(self) -> tuple[dict[str, list[Span]], dict[str, int]]:
        kept: dict[str, list[Span]] = {}
        reasons = {"error": 0, "slow": 0, "healthy_sampled": 0, "dropped": 0}
        step = max(1, round(1.0 / max(self.healthy_sample_rate, 0.01)))
        healthy_seen = 0
        for trace_id, spans in self._spans_by_trace.items():
            has_error = any(s.status != "OK" for s in spans)
            max_dur = max(s.duration_ms for s in spans)
            if has_error:
                kept[trace_id] = spans
                reasons["error"] += 1
            elif max_dur >= self.slow_threshold_ms:
                kept[trace_id] = spans
                reasons["slow"] += 1
            else:
                if healthy_seen % step == 0:
                    kept[trace_id] = spans
                    reasons["healthy_sampled"] += 1
                else:
                    reasons["dropped"] += 1
                healthy_seen += 1
        return kept, reasons


if __name__ == "__main__":
    col = TelemetryCollector(slow_threshold_ms=200.0, healthy_sample_rate=0.2)
    for i in range(10):
        tp = new_traceparent()
        gw = col.record_span(tp, "api-gateway", "POST /checkout", 18.0 + i * 2)
        if i == 3:
            col.record_span(col.child_header(gw), "payments-svc", "charge", 412.0, status="ERROR", msg="stripe timeout")
        elif i == 7:
            col.record_span(col.child_header(gw), "inventory-svc", "reserve", 245.0, status="OK", msg="lock contention")
        else:
            col.record_span(col.child_header(gw), "inventory-svc", "reserve", 14.0 + i)
    kept, stats = col.tail_sample()
    print("p50_ms:", col.percentile(0.50), "p95_ms:", col.percentile(0.95))
    print("tail_sample_stats:", stats, "kept_traces:", len(kept))
    err_log = [s.logs[0] for spans in kept.values() for s in spans if s.logs and s.status == "ERROR"][0]
    print("correlated_error_log:", json.dumps(err_log))
```

**Line-by-Line Explanation:**
- **Line 22 (`status: str`):** Sets up the structured data or rule configuration used by the demo.
- **Line 23 (`logs: list[dict]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 26 (`new_traceparent`):** Defines the core reusable function for this practical lab.
- **Line 27 (`trace_id`):** Sets up the structured data or rule configuration used by the demo.
- **Line 28 (`span_id`):** Sets up the structured data or rule configuration used by the demo.
- **Line 29 (`return f"00-{trace_id}-{span_id}-01"`):** Returns the verified result so both callers and automated tests can check it.
