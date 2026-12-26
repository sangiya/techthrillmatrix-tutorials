import asyncio
import time
from loader import one_by_one, together


def timed(job):
    start = time.perf_counter()
    print(asyncio.run(job))
    seconds = time.perf_counter() - start
    print(f"{seconds:.0f} seconds")


if __name__ == "__main__":
    names = ["Weather", "News", "Prices"]
    timed(one_by_one(names))
    timed(together(names))
