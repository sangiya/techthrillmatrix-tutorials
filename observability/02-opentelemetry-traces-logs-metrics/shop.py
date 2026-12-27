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
