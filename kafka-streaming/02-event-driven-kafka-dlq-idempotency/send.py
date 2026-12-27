import json

from confluent_kafka import Producer

SERVER = "localhost:9092"
ORDERS = [
    {"id": 1, "customer": "Ann", "pizzas": 2},
    {"id": 2, "customer": "Ben", "pizzas": 1},
    {"id": 3, "customer": "Ann", "pizzas": -5},
    {"id": 1, "customer": "Ann", "pizzas": 2},
]


def send(server=SERVER, orders=ORDERS):
    producer = Producer({"bootstrap.servers": server})
    for order in orders:
        text = json.dumps(order)
        name = order["customer"]
        producer.produce("orders", text, key=name)
    producer.flush()


if __name__ == "__main__":
    send()
    print("4 orders sent")
