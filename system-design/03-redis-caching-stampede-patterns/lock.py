from shop import cache, get_product


def get_with_lock(product):
    with cache.lock(f"lock:{product}", timeout=10):
        return get_product(product)
