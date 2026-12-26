# Python Functions and Modules

Write code once and use it many times. Build a shop receipt with two files.

## What you will learn

- How to write a function with parameters and a return value
- How to give a parameter a default value
- How to split a program into modules and import them

## Setup

Finish [Decisions and Loops](../06-decisions-and-loops/lesson.md) first. Create a folder named `receipt` and open it in VS Code. Both files of this lesson must be in the same folder.

## Theory

- `def` makes a function. Nothing runs until you call it by its name.
- A **parameter** is the name in the function. An **argument** is the value you send.
- `return` sends the result back and ends the function. Without `return`, the result is `None`.
- A **default value** makes a parameter optional.
- Names made inside a function live only there. Code outside cannot use them.
- A **module** is a Python file. `import` lets one file use the functions of another.

### Try the small examples

`area.py` prints 12 and 20.

```python
def area(width, height):
    return width * height


print(area(4, 3))
print(area(10, 2))
```

`greet.py` prints `Hello, Asha!` and `Welcome, Ben!`

```python
def greet(name, word="Hello"):
    return f"{word}, {name}!"


print(greet("Asha"))
print(greet("Ben", word="Welcome"))
```

`library.py` uses two modules that come with Python. It prints 5 and 2027.

```python
import math
from datetime import date

print(math.ceil(4.2))
print(date(2027, 1, 1).year)
```

## Code

`money.py` does the calculations.

```python
def subtotal(price, quantity):
    return price * quantity


def apply_discount(amount, percent=0):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be 0 to 100")
    return round(amount - amount * percent / 100, 2)
```

`receipt.py` uses them.

```python
from money import apply_discount, subtotal


def make_receipt(items, percent=0):
    lines = []
    total = 0
    for name, price, quantity in items:
        amount = subtotal(price, quantity)
        lines.append(f"{name}: {amount}")
        total += amount
    lines.append(f"Total: {apply_discount(total, percent)}")
    return lines


if __name__ == "__main__":
    items = [("Pen", 20, 3), ("Book", 150, 2)]
    for line in make_receipt(items, percent=10):
        print(line)
```

- **`money.py`, lines 6-7:** `raise` stops the function with an error when the percent is impossible.
- **`receipt.py`, line 1:** Take two functions from `money.py`. Do not write `.py` in the import.
- **Line 7:** Each item has three parts, so the loop gives each part a name.
- **Line 15:** This block runs only when you start `receipt.py` yourself. It does not run when another file imports it.

## Run it

```text
$ python receipt.py
Pen: 60
Book: 300
Total: 324.0
```

## Test it

```text
$ python -m unittest
Ran 5 tests
OK
```

Small functions are easy to test. `money.py` is tested without printing a receipt.

## Common mistakes

- **Printing instead of returning.** `total = add(2, 3)` is `None` when `add` only prints. Use `return`.
- **A file named like a Python module.** If your file is called `random.py`, `import random` loads your file and `random.randint` fails. Rename your file.
- **Forgetting the brackets.** `area` is the function itself. `area(4, 3)` calls it.
- **A list as a default value.** `def add(x, items=[])` keeps the same list for every call. Use `items=None` and make a new list inside.

## Practice

1. Write `is_even(number)`. It returns `True` or `False`.
2. Add `add_tax(amount, percent)` to `money.py` and use it in the receipt.
3. Make a module `shapes.py` with `area` and `perimeter`. Import both in another file.
4. Write a test for each new function.

## Solutions

```python
# 1
def is_even(number):
    return number % 2 == 0

# 2, in money.py
def add_tax(amount, percent):
    return round(amount + amount * percent / 100, 2)

# 3, in shapes.py
def area(width, height):
    return width * height

def perimeter(width, height):
    return 2 * (width + height)

# 3, in another file
from shapes import area, perimeter
print(area(4, 3), perimeter(4, 3))  # 12 14

# 4
def test_add_tax(self):
    self.assertEqual(add_tax(100, 8), 108)
```

## Interview questions

1. **What is the difference between a parameter and an argument?** The parameter is the name in the function. The argument is the value in the call.
2. **What does a function return without `return`?** `None`.
3. **What does `if __name__ == "__main__"` do?** The block runs when you start the file, but not when another file imports it.
4. **What is the difference between a module and a package?** A module is one file. A package is a folder of modules.
5. **Why is a list a bad default value?** Python makes it once, so every call shares the same list.

## Next lesson

Strings and formatting: clean a list of names.

## Official references

- <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>
- <https://docs.python.org/3/tutorial/modules.html>
