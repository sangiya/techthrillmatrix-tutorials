# Redis Cache: Make a Slow Page Fast

Save slow answers in Redis, delete old data at the right time, and protect the database from a crowd.

## What you will learn

- Save an answer in Redis
- Delete old data at the right time
- Protect the database from a crowd

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Docker.DockerDesktop`<br>`docker run -d -p 6379:6379 redis:8`<br>`py -m pip install redis pytest` |
| macOS | `brew install redis`<br>`brew services start redis`<br>`pip install redis pytest` |
| Ubuntu | `sudo apt install redis-server python3-venv`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install redis pytest` |

Official pages: <https://redis.io/docs/latest/> and <https://redis.io/docs/latest/develop/clients/redis-py/>

## Theory

- **Cache**: a fast place for answers that you need again.
- **Redis**: a fast store that keeps data in memory.
- **Cache aside**: look in the cache first. If nothing is there, ask the database and save the answer.
- **End time (TTL)**: `ex=60` means that Redis deletes the data after 60 seconds.
- **Cache stampede**: the saved answer is gone, and many visitors ask the database at the same moment.
- **Lock**: only one visitor asks. The others wait and find the saved answer.

## Code

`shop.py`

```python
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
```

The cache, and a function that deletes old data.

`run.py`

```python
import time

from shop import cache, get_product

cache.delete("product:pizza")
for visit in (1, 2, 3):
    start = time.perf_counter()
    get_product("pizza")
    seconds = time.perf_counter() - start
    print(f"visit {visit}: {seconds:.3f} seconds")
```

Three visits.

`lock.py`

```python
from shop import cache, get_product


def get_with_lock(product):
    with cache.lock(f"lock:{product}", timeout=10):
        return get_product(product)
```

Only one visitor asks the database.

`crowd.py`

```python
import time
from concurrent.futures import ThreadPoolExecutor

import shop
from lock import get_with_lock

questions = []


def count(product):
    questions.append(product)
    time.sleep(0.2)
    return {"name": product, "price": 5}


def crowd(get):
    questions.clear()
    shop.cache.delete("product:pizza")
    with ThreadPoolExecutor(50) as visitors:
        list(visitors.map(get, ["pizza"] * 50))
    return len(questions)


shop.ask_database = count

if __name__ == "__main__":
    print("no lock:  ", crowd(shop.get_product), "questions")
    print("with lock:", crowd(get_with_lock), "question")
```

50 visitors at the same time.

`test_shop.py`

```python
from crowd import crowd, questions
from lock import get_with_lock
from shop import cache, change_price, get_product


def test_second_visit_uses_the_cache():
    cache.delete("product:pizza")
    questions.clear()
    get_product("pizza")
    get_product("pizza")
    assert questions == ["pizza"]       # only one question


def test_new_price_deletes_the_old_one():
    get_product("pizza")
    change_price("pizza", 6)
    assert cache.get("product:pizza") is None


def test_lock_asks_only_once():
    assert crowd(get_with_lock) == 1
```

Three tests. Redis must run on your computer.

## Run it

```text
python run.py
python crowd.py
```

## Test it

```text
python -m pytest -q
...
3 passed
```

## Common mistakes

- No end time: old data stays forever, and the memory gets full. Use `ex=60`.
- One key for all users: Ben sees the cart of Ann. Put the user id into the key.
- Delete the key before the database is changed: another visitor can save the old price again. Change the database first.

## Practice

1. Keep the data for five minutes.
2. Look how many seconds are left.
3. Visit a second product, for example pasta.

## Solutions

1. `cache.set(key, json.dumps(data), ex=300)`

2. `print(cache.ttl("product:pizza"))`

3. `get_product("pasta")`. The first visit is slow, because pasta has its own key.

## Interview questions

**What is cache aside?**
Look in the cache first. If nothing is there, ask the database and save the answer in the cache.

**What is a cache stampede?**
The saved answer is gone, and many visitors ask the database at once. A lock lets only one ask.

**How do you keep the cache right?**
Change the database, then delete the key. An end time helps when you forget one place.

## Next lesson

System design: one big app, or many small ones?
