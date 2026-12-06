import unittest
from rate_limiter_idempotency import PaymentApiSimulator


class RateLimiterIdempotencyTests(unittest.TestCase):
    def test_idempotency_prevents_double_charge_on_retry(self):
        api = PaymentApiSimulator(rate_capacity=5, refill_per_sec=1.0)
        first = api.charge(49, "key-101", 1.0)
        retry = api.charge(49, "key-101", 1.2)
        self.assertEqual(first["tx_id"], "tx_1")
        self.assertFalse(first["replayed"])
        self.assertEqual(retry["tx_id"], "tx_1")
        self.assertTrue(retry["replayed"])
        self.assertEqual(len(api.ledger_charges), 1)

    def test_token_bucket_throttles_burst_and_recovers(self):
        api = PaymentApiSimulator(rate_capacity=2, refill_per_sec=1.0)
        self.assertEqual(api.charge(10, "k1", 0.0)["status"], 201)
        self.assertEqual(api.charge(20, "k2", 0.1)["status"], 201)
        self.assertEqual(api.charge(30, "k3", 0.2)["status"], 429)
        self.assertEqual(api.charge(30, "k3", 1.5)["status"], 201)


if __name__ == "__main__":
    unittest.main()
