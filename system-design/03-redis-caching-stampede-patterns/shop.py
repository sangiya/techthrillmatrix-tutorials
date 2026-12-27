import json
import time

import redis

cache = redis.Redis(decode_responses=True)


def ask_database(product):
    time.sleep(1)                       # a slow database
    return {"name": product, "price": 5}


def get_product(product):
    key = f"product:{product}"
    saved = cache.get(key)
    if saved:
        return json.loads(saved)

    data = ask_database(product)
    cache.set(key, json.dumps(data), ex=60)
    return data


def change_price(product, price):
    # ... save the new price in the database first ...
    cache.delete(f"product:{product}")
