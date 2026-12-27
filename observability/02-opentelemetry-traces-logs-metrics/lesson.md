# Traces, Logs and Metrics: Find the Slow Step

Build a small shop, find the slow step with a trace, find the reason of an error with a log, and count orders with a metric.

## What you will learn

- Find the slow step with a trace
- Find the error with a log
- Count orders with a metric

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Python.Python.3.14`<br>`py -m pip install opentelemetry-sdk pytest` |
| macOS | `brew install python`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install opentelemetry-sdk pytest` |
| Ubuntu | `sudo apt install python3-venv`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install opentelemetry-sdk pytest` |

Official pages: <https://opentelemetry.io/docs/languages/python/> and <https://opentelemetry.io/docs/concepts/signals/>

## Theory

- **Metric**: a number over time. It tells you that something is wrong.
- **Trace**: the way of one request, step by step. It shows where.
- **Span**: one step inside a trace, with a name, a start and an end.
- **Log**: a line of text about one moment. It tells you why.
- **Trace number (trace ID)**: the same for all steps and logs of one request.

## Code

`telemetry.py`

```python
from opentelemetry import metrics, trace
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter, SimpleSpanProcessor)


def show(span):
    ms = (span.end_time - span.start_time) / 1_000_000
    trace_id = f"{span.context.trace_id:032x}"[:6]
    return f"{trace_id}  {span.name:<12} {ms:4.0f} ms\n"


provider = TracerProvider()
provider.add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter(formatter=show)))
trace.set_tracer_provider(provider)

reader = InMemoryMetricReader()
metrics.set_meter_provider(MeterProvider([reader]))
```

Switches traces and metrics on, and shows every span in one line.

`shop.py`

```python
import time

from opentelemetry import metrics, trace

import telemetry

tracer = trace.get_tracer("shop")
orders = metrics.get_meter("shop").create_counter("orders")


def log(text):
    span = trace.get_current_span().get_span_context()
    print(f"{span.trace_id:032x}"[:6], "", text)


def check_stock():
    with tracer.start_as_current_span("check_stock"):
        time.sleep(0.05)


def pay(money):
    with tracer.start_as_current_span("pay"):
        time.sleep(0.4)
        if money < 5:
            log("ERROR: not enough money")
        return money >= 5


def order(money):
    with tracer.start_as_current_span("order"):
        check_stock()
        ok = pay(money)
        orders.add(1, {"ok": ok})


if __name__ == "__main__":
    order(10)
    order(2)
```

The shop with three spans, one log and one metric.

`test_shop.py`

```python
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter)

import shop
import telemetry

spans = InMemorySpanExporter()
telemetry.provider.add_span_processor(SimpleSpanProcessor(spans))


def test_one_order_is_one_trace():
    spans.clear()
    shop.order(10)
    found = spans.get_finished_spans()
    names = [s.name for s in found]
    assert names == ["check_stock", "pay", "order"]
    assert len({s.context.trace_id for s in found}) == 1


def test_log_has_the_trace_number(capsys):
    spans.clear()
    shop.order(2)
    number = spans.get_finished_spans()[0].context.trace_id
    assert f"{number:032x}"[:6] in capsys.readouterr().out


def test_orders_are_counted():
    data = telemetry.reader.get_metrics_data()
    metric = data.resource_metrics[0].scope_metrics[0].metrics[0]
    assert sum(p.value for p in metric.data.data_points) == 2
```

Three tests.

## Run it

```text
python shop.py

04fdee  check_stock    50 ms
04fdee  pay           400 ms
04fdee  order         451 ms
d03a33  check_stock    51 ms
d03a33  ERROR: not enough money
d03a33  pay           402 ms
d03a33  order         454 ms

Your numbers are different every time.
```

## Test it

```text
python -m pytest -q
...
3 passed
```

## Common mistakes

- Card numbers or passwords in a log. Write only the order number.
- The user number as a label of a metric: every user makes a new line, and that is expensive.
- Logs without the trace number: you cannot find the lines of one request.

## Practice

1. Add a new step: send_email.
2. Write a log when the order is good.
3. Count the errors with a second metric.

## Solutions

1. ```python
with tracer.start_as_current_span("send_email"):
    time.sleep(0.1)
```

2. Inside `order`: `if ok: log("order is good")`

3. `errors = metrics.get_meter("shop").create_counter("errors")`, then `errors.add(1)`

## Interview questions

**What are the three pillars of observability?**
Metrics tell you that something is wrong. Traces show where. Logs tell you why.

**How do you find the logs of one request?**
Every line has the trace number. Search for this number.

**What is a span?**
One step inside a trace, with a name, a start and an end.

## Next lesson

Networking: follow one request through the internet.
