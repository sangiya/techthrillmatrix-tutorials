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
