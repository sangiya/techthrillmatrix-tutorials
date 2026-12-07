"""Kafka Partitioned Event Log, Idempotent Consumer & Dead-Letter Queue Router.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import hashlib


@dataclass(frozen=True)
class EventRecord:
    event_id: str
    partition_key: str
    payload: dict
    offset: int = 0
    attempts: int = 0


@dataclass
class PartitionBroker:
    num_partitions: int = 4
    partitions: dict[int, list[EventRecord]] = field(default_factory=dict)
    dlq: list[tuple[EventRecord, str]] = field(default_factory=list)

    def __post_init__(self) -> None:
        for p in range(self.num_partitions):
            self.partitions.setdefault(p, [])

    def partition_for(self, key: str) -> int:
        digest = hashlib.sha256(key.encode()).digest()
        return int.from_bytes(digest[:4], "big") % self.num_partitions

    def produce(self, event_id: str, partition_key: str, payload: dict) -> tuple[int, int]:
        p = self.partition_for(partition_key)
        offset = len(self.partitions[p])
        self.partitions[p].append(EventRecord(event_id, partition_key, payload, offset=offset))
        return p, offset


class IdempotentConsumer:
    """Commits partition offsets only after durable dedup or DLQ handoff."""

    def __init__(self, broker: PartitionBroker, max_retries: int = 3) -> None:
        self.broker = broker
        self.max_retries = max_retries
        self.committed_offsets: dict[int, int] = {p: 0 for p in range(broker.num_partitions)}
        self.seen_event_ids: set[str] = set()
        self.processed_orders: list[str] = []

    def poll_and_process(self, handler) -> dict[str, int]:
        stats = {"processed": 0, "deduped": 0, "retried": 0, "dlq": 0}
        for p, records in self.broker.partitions.items():
            idx = self.committed_offsets[p]
            while idx < len(records):
                rec = records[idx]
                if rec.event_id in self.seen_event_ids:
                    stats["deduped"] += 1
                    idx += 1
                    self.committed_offsets[p] = idx
                    continue

                last_err = ""
                succeeded = False
                for attempt in range(1, self.max_retries + 1):
                    try:
                        handler(rec)
                        succeeded = True
                        break
                    except Exception as exc:  # simulated transient/poison failure
                        last_err = str(exc)
                        if attempt < self.max_retries:
                            stats["retried"] += 1

                if succeeded:
                    self.seen_event_ids.add(rec.event_id)
                    self.processed_orders.append(rec.event_id)
                    stats["processed"] += 1
                else:
                    self.broker.dlq.append((rec, f"failed_after_{self.max_retries}_attempts:{last_err}"))
                    stats["dlq"] += 1
                idx += 1
                self.committed_offsets[p] = idx
        return stats


if __name__ == "__main__":
    broker = PartitionBroker(num_partitions=4)
    broker.produce("evt-100", "order-A", {"amount": 49.0})
    broker.produce("evt-100", "order-A", {"amount": 49.0})  # producer retry duplicate
    broker.produce("evt-101", "order-A", {"amount": 19.0})
    broker.produce("evt-bad", "order-B", {"poison": True})
    broker.produce("evt-102", "order-C", {"amount": 85.0})

    def process(rec: EventRecord) -> None:
        if rec.payload.get("poison"):
            raise ValueError("malformed_schema_v2")

    consumer = IdempotentConsumer(broker, max_retries=3)
    summary = consumer.poll_and_process(process)
    print("summary:", summary)
    print("committed_offsets:", consumer.committed_offsets)
    print("dlq_count:", len(broker.dlq), "dlq_event:", broker.dlq[0][0].event_id, broker.dlq[0][1])
