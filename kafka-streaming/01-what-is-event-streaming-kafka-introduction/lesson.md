# Kafka basics: follow one order

Maya buys two notebooks. The shop must reduce its stock and send a receipt. Those two jobs can run independently, and the email service is allowed to fail without blocking the stock update. Follow Order 42 to see how Kafka makes that possible.

## The three roles

| Role | What it does | In our shop |
| --- | --- | --- |
| Producer | An application that writes events into Kafka | Checkout publishes an Order Placed record for Order 42. The record holds the order id, the item, and the quantity |
| Topic | A named, durable log of related events | Kafka appends the record to the `orders` topic and keeps it for the configured retention period |
| Consumer | An application that reads events and performs a business action | The inventory group subtracts two notebooks. A separate email group sends Maya a receipt |

Kafka stores and serves the record. It does not decide what the shop should do with it. The consumers apply the business logic. Reading a record does not delete it, so several consumer groups can read the same event and track their progress independently.

## Partitions and offsets

Kafka divides a topic into one or more partitions. Each partition is an append-only log, and an offset is the position of a record inside its partition. Kafka guarantees order within one partition, not across different partitions. If you use the order id as the partition key, every event for Order 42 goes to the same partition and stays in order.

| Offset in our example partition | Record |
| --- | --- |
| 0 | Order 41 was placed |
| 1 | Order 42 was placed |
| 2 | Order 43 was placed |

A consumer commits the offset of the last record it finished. Suppose the email group finishes Order 41 and commits offset 1 as its next position. If it crashes before reading Order 42, it restarts from offset 1 and reads Order 42, then Order 43, as long as Kafka still retains those records. It does not replay the topic from the beginning.

## When to use Kafka, and when not to

Use Kafka when several independent services need the same event, when services should not call each other directly, and when you can accept eventual consistency. Do not reach for Kafka when one service simply needs to call another and wait for the answer; a direct request and response is simpler.

## Practice

Run `python intro_lab.py` to publish three events in the local Python model. It models one partition and two reading positions without requiring a Kafka server. Email starts at offset 1 and reads orders 42 and 43. Inventory starts at offset 0 and reads orders 41, 42, and 43.

Before running `python -m unittest -v test_intro_lab`, predict what a reader will get at offset 3. Then add an order and check your prediction again.

## Check your understanding

1. Which application publishes Order 42? Checkout, the producer.
2. Which application subtracts the notebooks? Inventory, a consumer.
3. Does reading delete a retained event? No. Other groups can read it while Kafka keeps it.
4. What must you know for an offset to identify a record? Its partition.
5. Where does Kafka guarantee ordering? Inside a single partition.

Continue with [Chapter 2](../02-event-driven-kafka-dlq-idempotency/README.md) for delivery failures, retries, and duplicate handling.

## Official references

- [Apache Kafka introduction](https://kafka.apache.org/intro/)

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Model one Kafka partition and two reading positions with plain Python."""

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderPlaced:
    order_id: int
    item: str
    quantity: int


def publish_order(orders: list[OrderPlaced], event: OrderPlaced) -> int:
    offset = len(orders)
    orders.append(event)
    return offset


def read_orders(orders: list[OrderPlaced], next_offset: int) -> list[OrderPlaced]:
    if not 0 <= next_offset <= len(orders):
        raise ValueError("Offset must be within this partition")
    return orders[next_offset:]


if __name__ == "__main__":
    orders: list[OrderPlaced] = []
    for order_id, quantity in [(41, 1), (42, 2), (43, 1)]:
        offset = publish_order(orders, OrderPlaced(order_id, "notebook", quantity))
        print(f"Published Order {order_id} at offset {offset}")

    print("Email reads:", [order.order_id for order in read_orders(orders, 1)])
    print("Inventory reads:", [order.order_id for order in read_orders(orders, 0)])
```

**Line-by-Line Explanation:**
- **Line 6 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 13 (`publish_order`):** Defines the core reusable function for this practical lab.
- **Line 14 (`offset`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`return offset`):** Returns the verified result so both callers and automated tests can check it.
- **Line 19 (`read_orders`):** Defines the core reusable function for this practical lab.
- **Line 20 (`if not 0 <= next_offset <= len(orders):`):** Applies the safety guardrail or business rule check before continuing.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Event Streaming (Kafka Basics: Producer, Topic, and Consumer) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Event Streaming, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Event Streaming implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
