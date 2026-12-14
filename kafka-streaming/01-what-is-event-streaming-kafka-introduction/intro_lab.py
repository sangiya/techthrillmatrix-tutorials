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
