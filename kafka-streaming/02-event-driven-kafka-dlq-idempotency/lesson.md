# Kafka in Python: Lose No Order

Send pizza orders to Kafka, read them in the kitchen, put a wrong order aside, and cook every order only once.

## What you will learn

- Send and read messages with Python
- Keep the messages of one customer in order
- Put a wrong message aside
- Do every order only once

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Docker.DockerDesktop`<br>`docker run -d -p 9092:9092 apache/kafka:4.1.1`<br>`py -m pip install confluent-kafka pytest` |
| macOS | `brew install --cask docker-desktop`<br>`docker run -d -p 9092:9092 apache/kafka:4.1.1`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install confluent-kafka pytest` |
| Ubuntu | `sudo apt install docker.io python3-venv`<br>`sudo docker run -d -p 9092:9092 apache/kafka:4.1.1`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install confluent-kafka pytest` |

Official pages: <https://kafka.apache.org/quickstart> and <https://docs.confluent.io/kafka-clients/python/current/overview.html>

## Theory

- **Topic**: a list of messages.
- **Producer**: sends messages. **Consumer**: reads them.
- **Partition**: a lane inside a topic. The order is right only inside one lane.
- **Key**: messages with the same key go into the same lane.
- **Commit**: tells Kafka that you have finished this message.
- **Dead letter topic**: a second topic for messages that make problems.
- **Idempotent**: doing it two times gives the same result as one time.

Our kitchen keeps the finished orders in its memory. After a restart they are gone. In a real shop, save the number of the order in your database, together with the result.

## Code

`send.py`

```python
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
```

Sends four orders. Order 3 is wrong, and order 1 comes two times.

`kitchen.py`

```python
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
```

Reads the orders.

`test_kitchen.py`

```python
import json

import pytest
from confluent_kafka import Consumer, Producer

import kitchen
from send import send


@pytest.fixture
def server():
    # a small Kafka for tests, inside the library
    kafka = Producer({"bootstrap.servers": "test",
                      "test.mock.num.brokers": 1})
    broker = list(kafka.list_topics().brokers.values())[0]
    kitchen.done.clear()
    yield f"{broker.host}:{broker.port}"


def test_the_whole_way(server, capsys):
    send(server)
    kitchen.start(server, stop_after=4)
    out = capsys.readouterr().out
    assert "order 2: cooked" in out
    assert "order 3: problem" in out
    assert "order 1: already done" in out


def test_problem_goes_to_its_own_topic(server):
    send(server)
    kitchen.start(server, stop_after=4)
    reader = Consumer({"bootstrap.servers": server,
                       "group.id": "boss",
                       "auto.offset.reset": "earliest"})
    reader.subscribe(["orders-problems"])
    message = reader.poll(20)
    assert json.loads(message.value())["id"] == 3
    reader.close()
```

The library has a small Kafka inside for tests, so you do not need a server for them.

## Run it

```text
python send.py
4 orders sent

python kitchen.py
order 1: cooked
order 3: problem, wrong number of pizzas
order 1: already done
order 2: cooked

Your lines can have another order. Stop the kitchen with Ctrl + C.
```

## Test it

```text
python -m pytest -q
..
2 passed
```

## Common mistakes

- Commit before the work: when the program stops, this order is lost.
- No key: the orders of one customer can change their order.
- The finished orders only in the memory: after a restart they are gone. Save them in a database.

## Practice

1. Send an order of your own.
2. Read the topic with the problems.
3. Start the kitchen again. What happens?

## Solutions

1. `send(orders=[{"id": 9, "customer": "Sam", "pizzas": 3}])`

2. Use a consumer with another `group.id` and `consumer.subscribe(["orders-problems"])`.

3. Nothing. All orders are committed, so the kitchen waits for new ones.

## Interview questions

**How does Kafka keep messages in order?**
Only inside one partition. The same key always goes to the same partition.

**What do you do when a message comes two times?**
Every message has an ID. Save it, and skip a message that you did already.

**What is a dead letter topic?**
A place for messages that make problems. The normal work goes on.

## Next lesson

Kafka: consumer groups.
