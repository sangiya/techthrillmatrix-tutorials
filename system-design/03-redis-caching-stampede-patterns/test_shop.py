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
