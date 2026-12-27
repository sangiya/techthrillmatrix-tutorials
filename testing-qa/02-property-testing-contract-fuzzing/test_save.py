from hypothesis import given, strategies as st

from save import load, save

orders = st.fixed_dictionaries({
    "name": st.text(),
    "count": st.integers(min_value=1, max_value=99),
})


@given(orders)
def test_save_and_load(order):
    assert load(save(order)) == order
