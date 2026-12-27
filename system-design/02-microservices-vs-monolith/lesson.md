# Monolith or Microservices? Build Both

Build the same small shop in two ways, measure the speed, and keep taking orders when one service is down.

## What you will learn

- Build the same shop in two ways
- Call another service with a time limit
- Work on when a service is down
- Choose the right way for your team

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Python.Python.3.14`<br>`py -m pip install flask requests pytest` |
| macOS | `brew install python`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install flask requests pytest` |
| Ubuntu | `sudo apt install python3-venv`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install flask requests pytest` |

Official pages: <https://flask.palletsprojects.com/> and <https://requests.readthedocs.io/>

## Theory

- **Monolith**: one app with all parts inside. The parts use normal function calls.
- **Microservices**: many small apps. Each one does one job, and they talk over the network.
- **Timeout**: how long your program waits for an answer.
- **Plan B (fallback)**: what your program does when there is no answer.
- **Modular monolith**: one app with clear parts inside. You can cut out one part later.

Start with one app when your team is small. Cut out a service when many teams must release alone, or when one part needs much more power.

## Code

`one_app.py`

```python
stock = {"pizza": 5}


def take(product):
    stock[product] -= 1
    return stock[product]


def order(product):
    left = take(product)     # a normal function call
    return f"order OK, {left} left"


if __name__ == "__main__":
    print(order("pizza"))
```

The whole shop in one program.

`stock_service.py`

```python
from flask import Flask

app = Flask(__name__)
stock = {"pizza": 5}


@app.post("/take/<product>")
def take(product):
    stock[product] -= 1
    return {"left": stock[product]}


if __name__ == "__main__":
    app.run(port=5001)
```

Only the stock, as a small web service.

`order_service.py`

```python
import requests

STOCK = "http://127.0.0.1:5001"


def order(product):
    url = f"{STOCK}/take/{product}"
    try:
        answer = requests.post(url, timeout=2)
        answer.raise_for_status()
    except requests.RequestException:
        return "order saved, we check the stock later"
    return f"order OK, {answer.json()['left']} left"


if __name__ == "__main__":
    print(order("pizza"))
```

Calls the stock service with a time limit, and has a plan B.

`speed.py`

```python
import time

import one_app
import order_service


def average(order):
    start = time.perf_counter()
    for _ in range(100):
        order("pizza")
    return (time.perf_counter() - start) * 10


print(f"one app:      {average(one_app.order):.3f} ms")
print(f"two services: {average(order_service.order):.3f} ms")
```

The average time of 100 orders. Your numbers will be different.

`test_shop.py`

```python
import threading

from werkzeug.serving import make_server

import one_app
import order_service
import stock_service


def test_one_app():
    one_app.stock["pizza"] = 5
    assert one_app.order("pizza") == "order OK, 4 left"


def test_two_services():
    stock_service.stock["pizza"] = 5
    server = make_server("127.0.0.1", 5001, stock_service.app)
    threading.Thread(target=server.serve_forever).start()
    try:
        assert order_service.order("pizza") == "order OK, 4 left"
    finally:
        server.shutdown()
        server.server_close()


def test_stock_service_is_down():
    answer = order_service.order("pizza")
    assert answer == "order saved, we check the stock later"
```

Three tests. Stop the stock service before you start them.

## Run it

```text
python one_app.py

# terminal 1
python stock_service.py

# terminal 2
python order_service.py
python speed.py
```

## Test it

```text
python -m pytest -q
...
3 passed
```

## Common mistakes

- No timeout: your program can wait forever.
- Too many services for a small team.
- No plan B: one service is down, and the whole shop stops.

## Practice

1. Add pasta to the stock.
2. Wait only one second.
3. Add an address that shows the stock.

## Solutions

1. `stock = {"pizza": 5, "pasta": 8}`

2. `requests.post(url, timeout=1)`

3. ```python
@app.get("/stock")
def show_stock():
    return stock
```

## Interview questions

**What is the difference between a monolith and microservices?**
A monolith is one app with function calls. Microservices are many apps with network calls.

**What do you do when a service does not answer?**
Use a timeout and have a plan B, for example save the order for later.

**When do you choose microservices?**
When many teams must release alone, or one part needs much more power.

## Next lesson

Observability: traces, logs and metrics.
