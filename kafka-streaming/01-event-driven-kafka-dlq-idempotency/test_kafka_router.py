import unittest

from kafka_router import EventRecord, IdempotentConsumer, PartitionBroker


class TestKafkaRouter(unittest.TestCase):
    def test_same_key_preserves_partition_and_order(self) -> None:
        broker = PartitionBroker(num_partitions=6)
        p1, o1 = broker.produce("e1", "acct-99", {"step": 1})
        p2, o2 = broker.produce("e2", "acct-99", {"step": 2})
        self.assertEqual(p1, p2)
        self.assertEqual((o1, o2), (0, 1))

    def test_dedup_transient_retry_and_dlq_routing(self) -> None:
        broker = PartitionBroker(num_partitions=3)
        broker.produce("e-ok", "k1", {"ok": True})
        broker.produce("e-ok", "k1", {"ok": True})
        broker.produce("e-flaky", "k2", {"flaky": True})
        broker.produce("e-poison", "k3", {"poison": True})

        attempts = {"e-flaky": 0}

        def handler(rec: EventRecord) -> None:
            if rec.payload.get("poison"):
                raise RuntimeError("bad_json")
            if rec.payload.get("flaky"):
                attempts["e-flaky"] += 1
                if attempts["e-flaky"] < 2:
                    raise TimeoutError("downstream_503")

        consumer = IdempotentConsumer(broker, max_retries=3)
        stats = consumer.poll_and_process(handler)
        self.assertEqual(stats, {"processed": 2, "deduped": 1, "retried": 3, "dlq": 1})
        self.assertEqual(consumer.processed_orders, ["e-ok", "e-flaky"])
        self.assertEqual(broker.dlq[0][0].event_id, "e-poison")


if __name__ == "__main__":
    unittest.main()
