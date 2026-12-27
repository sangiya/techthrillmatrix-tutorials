"""Save an order as text, and read it again."""
import json


def save(order):
    return json.dumps(order)


def load(text):
    return json.loads(text)
