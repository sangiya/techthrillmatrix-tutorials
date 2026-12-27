import time

from shop import cache, get_product

cache.delete("product:pizza")
for visit in (1, 2, 3):
    start = time.perf_counter()
    get_product("pizza")
    seconds = time.perf_counter() - start
    print(f"visit {visit}: {seconds:.3f} seconds")
