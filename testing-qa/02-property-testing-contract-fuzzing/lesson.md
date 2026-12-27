# Property Testing: Let Python Find the Bug

Share a bill between friends, write a rule, and let Hypothesis find the smallest wrong input.

## What you will learn

- Write a rule instead of single examples
- Let Hypothesis try 100 inputs
- Read the smallest wrong example
- Test save and load

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Python.Python.3.14`<br>`py -m pip install pytest hypothesis` |
| macOS | `brew install python`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install pytest hypothesis` |
| Ubuntu | `sudo apt install python3-venv`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install pytest hypothesis` |

Official pages: <https://hypothesis.readthedocs.io/> and <https://docs.pytest.org/>

## Theory

- **Example test**: one input, one answer.
- **Property test**: a rule that is true for all inputs, for example: the parts together are the price.
- **Strategy**: tells Hypothesis which inputs are possible.
- **Shrinking**: Hypothesis makes a wrong input smaller, until you see the smallest one.
- Hypothesis tries 100 inputs for each test. Change it with `@settings(max_examples=1000)`.

## Code

`shop.py`

```python
def share_first_try(price, friends):
    part = price // friends
    return [part] * friends


def share(price, friends):
    part, rest = divmod(price, friends)
    return [part + 1] * rest + [part] * (friends - rest)
```

`share_first_try` loses the rest. `share` gives one cent more to some friends.

`test_shop.py`

```python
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
```

Change the import to `share_first_try as share` to see the bug.

`save.py`

```python
"""Save an order as text, and read it again."""
import json


def save(order):
    return json.dumps(order)


def load(text):
    return json.loads(text)
```

Save an order as text and read it again.

`test_save.py`

```python
from hypothesis import given, strategies as st

from save import load, save

orders = st.fixed_dictionaries({
    "name": st.text(),
    "count": st.integers(min_value=1, max_value=99),
})


@given(orders)
def test_save_and_load(order):
    assert load(save(order)) == order
```

The rule: load of save is the same order.

## Run it

```text
python -m pytest -q
```

## Test it

```text
python -m pytest -q
....
4 passed
```

## Common mistakes

- The same code in the test and in the program: both have the same bug. Write a rule about the answer.
- Impossible inputs, for example zero friends. Set `min_value` and `max_value`.
- Only property tests. Keep some clear examples too.

## Practice

1. Write a rule: every friend gets a part.
2. Test `sorted`: two times gives the same list.
3. Try 1000 inputs.

## Solutions

1. `assert len(share(price, friends)) == friends`

2. ```python
@given(st.lists(st.integers()))
def test_sort(numbers):
    assert sorted(sorted(numbers)) == sorted(numbers)
```

3. `from hypothesis import settings`, then `@settings(max_examples=1000)` above the test.

## Interview questions

**What is property based testing?**
You write a rule. The tool tries many inputs to break it.

**Does it replace normal tests?**
No. Normal tests show clear examples. Property tests find the cases that you forgot.

**What is shrinking?**
The tool makes a wrong input smaller, so that you understand the bug quickly.

## Next lesson

System design: make a slow page fast with a cache.
