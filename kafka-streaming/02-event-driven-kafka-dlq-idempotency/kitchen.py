import json

from confluent_kafka import Consumer, Producer

SERVER = "localhost:9092"
done = set()


def cook(order):
    if order["pizzas"] < 1:
        raise ValueError("wrong number of pizzas")
    print(f"order {order['id']}: cooked")


def handle(order, producer):
    if order["id"] in done:
        print(f"order {order['id']}: already done")
        return
    try:
        cook(order)
    except ValueError as error:
        print(f"order {order['id']}: problem, {error}")
        text = json.dumps(order)
        producer.produce("orders-problems", text)
        producer.flush()
    done.add(order["id"])


def start(server=SERVER, stop_after=None):
    consumer = Consumer({
        "bootstrap.servers": server,
        "group.id": "kitchen",
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
    })
    producer = Producer({"bootstrap.servers": server})
    consumer.subscribe(["orders"])
    count = 0
    while stop_after is None or count < stop_after:
        message = consumer.poll(1)
        if message is None or message.error():
            continue
        handle(json.loads(message.value()), producer)
        consumer.commit(message)
        count += 1
    consumer.close()


if __name__ == "__main__":
    start()
