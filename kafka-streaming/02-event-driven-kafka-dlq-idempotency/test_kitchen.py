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
