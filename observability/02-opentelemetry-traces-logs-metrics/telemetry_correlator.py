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
