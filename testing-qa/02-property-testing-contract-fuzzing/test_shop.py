from hypothesis import given, strategies as st

from shop import share

prices = st.integers(min_value=0, max_value=100_000)
friends = st.integers(min_value=1, max_value=50)


def test_one_example():
    assert share(900, 3) == [300, 300, 300]


@given(prices, friends)
def test_no_money_is_lost(price, friends):
    assert sum(share(price, friends)) == price


@given(prices, friends)
def test_it_is_fair(price, friends):
    parts = share(price, friends)
    assert max(parts) - min(parts) <= 1
