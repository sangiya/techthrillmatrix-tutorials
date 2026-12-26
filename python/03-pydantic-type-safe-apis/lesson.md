# Python Data Checks with Pydantic

Stop wrong input before it enters your program. Build a check for shop orders.

## What you will learn

- Why type hints do not check anything when the program runs
- How to describe good data with a Pydantic model
- How to show all problems at once

## Setup

You need Python 3.10 or newer and the package `pydantic`.

| Computer | Install Python |
| --- | --- |
| Windows | `winget install -e 9NQ7512CXL7T` |
| macOS | `brew install python` |
| Ubuntu | `sudo apt install python3 python3-venv` |

Make a folder for the project. A virtual environment keeps its packages separate.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install pydantic
```

macOS and Ubuntu:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pydantic
```

Official pages: <https://docs.pydantic.dev/latest/> and <https://pypi.org/project/pydantic/>

## Theory

Think of a guard at a door. The guard checks each person once, at the door. Inside, nobody must check again.

- **Input is not safe.** It comes from people, files and other programs.
- **Type hints are notes for people and editors.** Python does not check them when the program runs.
- A **model** is a class that describes good data: names, types and limits.
- **Strict** means: do not change types. The text `"3"` is not the number 3.

`types_only.py` shows the problem. It prints 15, and then 33333, with no error.

```python
def total(price: int, quantity: int):
    return price * quantity


print(total(5, 3))
print(total(5, "3"))
```

## Code

`order.py` describes one good order.

```python
from pydantic import BaseModel, ConfigDict, Field


class Order(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    item: str = Field(min_length=1)
    quantity: int = Field(ge=1, le=100)
    price: int = Field(ge=0)

    def total(self):
        return self.quantity * self.price
```

- **`strict=True`:** wrong types are refused, not changed.
- **`extra="forbid"`:** unknown fields are refused.
- **`ge`** means greater than or equal. **`le`** means less than or equal.

`shop.py` uses the model. `model_validate` gives back an order, or raises `ValidationError`. `error.errors()` is a list with every problem.

`from_json.py` reads the order from a JSON text with `model_validate_json`.

## Run it

```text
$ python shop.py
['OK, total 60']
['item: string_too_short', 'quantity: int_type', 'price: greater_than_equal']
```

## Test it

```text
$ python -m unittest test_shop
Ran 5 tests
OK
```

Test the limits: 0, 1, 100 and 101. Most mistakes hide there.

## Common mistakes

- **Trusting type hints.** They do not stop wrong data. Check it at the door.
- **Forgetting strict mode.** Without it, Pydantic changes `"3"` to 3, and `True` to 1.
- **Stopping at the first problem.** The user corrects one field and sees the next error. Show all problems together.
- **Money as a decimal number.** `0.1 + 0.2` is `0.30000000000000004` in Python. Save the smallest unit, such as cents, as a whole number.

## Practice

1. Add a field `customer`. It must have at least 2 letters.
2. What does `check` give when the quantity is 101?
3. Send an order with an extra field `admin`. What happens?

## Solutions

1. Add this line to `Order`:

```python
    customer: str = Field(min_length=2)
```

2. `['quantity: less_than_equal']`
3. `['admin: extra_forbidden']`

## Interview questions

**Does Python check type hints when the program runs?**
No. They help people, editors and tools such as mypy. Python ignores them when the program runs.

**What is the difference between a dataclass and a Pydantic model?**
A dataclass stores data and does not check it. A Pydantic model checks the data when you create it.

**Why refuse unknown fields?**
You find spelling mistakes early. Also, a person cannot send a field such as `admin` that your program would save by accident.

**Where should you check input?**
Once, at the place where it enters the program. After that, the rest of the code can trust it.

**Why is `isinstance(True, int)` true?**
In Python, `bool` is a kind of `int`. So `True` counts as 1. Strict mode refuses it for a number field.

## Next lesson

[Build an API with FastAPI](../COURSE-PLAN.md): FastAPI uses the same models.

## Extra

`schema_contracts.py` is a second example. It does the same checks without a package.
