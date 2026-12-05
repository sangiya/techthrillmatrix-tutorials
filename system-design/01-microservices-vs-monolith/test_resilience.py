import unittest
from resilient_service_sim import CircuitBreaker


class CircuitBreakerTests(unittest.TestCase):
    def test_state_transitions_closed_open_half_open_closed(self):
        cb = CircuitBreaker(failure_threshold=2, recovery_timeout_ticks=2)
        fail = lambda: (_ for _ in ()).throw(RuntimeError("down"))
        ok = lambda: "OK"

        self.assertEqual(cb.call(0, fail), "UPSTREAM_ERROR")
        self.assertEqual(cb.state, "CLOSED")
        self.assertEqual(cb.call(1, fail), "UPSTREAM_ERROR")
        self.assertEqual(cb.state, "OPEN")
        self.assertEqual(cb.call(2, ok), "FALLBACK_FAST_FAIL")
        self.assertEqual(cb.call(3, ok), "OK")
        self.assertEqual(cb.state, "CLOSED")


if __name__ == "__main__":
    unittest.main()
