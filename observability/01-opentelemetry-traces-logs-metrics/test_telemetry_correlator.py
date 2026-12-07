import unittest

from telemetry_correlator import TelemetryCollector, new_traceparent, parse_traceparent


class TestTelemetryCorrelator(unittest.TestCase):
    def test_w3c_traceparent_propagation(self) -> None:
        hdr = new_traceparent()
        tid, sid = parse_traceparent(hdr)
        col = TelemetryCollector()
        parent = col.record_span(hdr, "edge", "GET /items", 10.0)
        child_hdr = col.child_header(parent)
        ctid, cparent = parse_traceparent(child_hdr)
        self.assertEqual(ctid, tid)
        self.assertEqual(cparent, parent.span_id)
        self.assertNotEqual(parent.span_id, sid)

    def test_tail_sampling_keeps_100_percent_of_errors_and_slow_traces(self) -> None:
        col = TelemetryCollector(slow_threshold_ms=150.0, healthy_sample_rate=0.1)
        err_tp = new_traceparent()
        col.record_span(err_tp, "auth", "verify", 22.0, status="ERROR", msg="jwt_expired")
        slow_tp = new_traceparent()
        col.record_span(slow_tp, "db", "query", 280.0, status="OK")
        for _ in range(9):
            col.record_span(new_traceparent(), "edge", "health", 5.0, status="OK")

        kept, stats = col.tail_sample()
        err_id, _ = parse_traceparent(err_tp)
        slow_id, _ = parse_traceparent(slow_tp)
        self.assertIn(err_id, kept)
        self.assertIn(slow_id, kept)
        self.assertEqual(stats["error"], 1)
        self.assertEqual(stats["slow"], 1)
        self.assertGreater(col.percentile(0.95), col.percentile(0.50))


if __name__ == "__main__":
    unittest.main()
