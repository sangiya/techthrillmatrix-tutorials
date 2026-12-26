# Python Variables, Types and Input

Store text and numbers, change one type into another, and build a shopping bill.

## What you will learn

- How to name and change a variable
- The four types you use every day
- Why `"5" + "3"` is not 8
- How to handle a wrong number without a crash

## Setup

Finish [Setup and First Program](../04-setup-and-first-program/lesson.md) first. Open your `python-course` folder and create `shopping_bill.py`.

## Theory

A variable is a name for a value. The `=` sign means "store the right side under this name". It does not mean "is equal to". For that, Python uses `==`.

| Type | Example | Used for |
| --- | --- | --- |
| `str` | `"Pen"` | Text |
| `int` | `3` | Whole numbers |
| `float` | `12.5` | Numbers with a decimal point |
| `bool` | `True` | Yes or no |

`input()` always gives a `str`. Change it with `int()` or `float()` before you calculate.

```text
>>> "5" + "3"
'53'
>>> int("5") + int("3")
8
```

## Code

`shopping_bill.py`

```python
def bill_total(price, quantity, discount_percent=0):
    subtotal = price * quantity
    discount = subtotal * discount_percent / 100
    return round(subtotal - discount, 2)


def read_number(text):
    try:
        return float(text)
    except ValueError:
        return None


if __name__ == "__main__":
    item = input("Item name: ")
    price = read_number(input("Price: "))
    quantity = read_number(input("Quantity: "))
    if price is None or quantity is None:
        print("Price and quantity must be numbers.")
    else:
        print(f"{item}: {bill_total(price, quantity)}")
```

- **Line 1:** `discount_percent=0` is a default. You can leave it out when you call the function.
- **Lines 2-4:** Each step has its own name, so the calculation reads like a sentence.
- **Lines 8-11:** Try to change the text to a number. If that fails, give back `None`, which means "no value".
- **Line 18:** Check for `None` before calculating.

## Run it

```text
$ python shopping_bill.py
Item name: Pen
Price: 120
Quantity: 3
Pen: 360.0
```

Run it again and type `ten` as the price:

```text
Price and quantity must be numbers.
```

## Test it

```text
$ python -m unittest
Ran 4 tests
OK
```

`test_shopping_bill.py` checks a normal total, a discount, a good number and a wrong one.

## Common mistakes

- **Calculating with text.** `"120" * 3` gives `120120120`. Convert the text first.
- **Mixing `=` and `==`.** `=` stores a value. `==` compares two values.
- **Surprising decimals.** `0.1 + 0.2` shows `0.30000000000000004`, because a computer stores most decimals approximately. For real money, use the `decimal` module.
- **Unclear names.** `x = 120` works, but `price = 120` explains itself.

## Practice

1. Ask for a birth year and print the age in 2030.
2. Change the program to ask for a discount too.
3. A negative quantity makes no sense. Make `bill_total` stop with `ValueError`.
4. Write a test for exercise 3.

## Solutions

```python
# 1
year = int(input("Birth year: "))
print(2030 - year)

# 2: inside the main part
discount = read_number(input("Discount %: ")) or 0
print(f"{item}: {bill_total(price, quantity, discount)}")

# 3: first lines of bill_total
if price < 0 or quantity < 0:
    raise ValueError("Price and quantity cannot be negative")

# 4
def test_negative_quantity(self):
    with self.assertRaises(ValueError):
        bill_total(100, -1)
```

## Interview questions

1. **Is Python dynamically typed?** Yes. A name has no fixed type, and the type belongs to the value. The same name can later point to a value of another type.
2. **Is Python strongly typed?** Yes. It does not silently join text and numbers. `"5" + 3` raises `TypeError`.
3. **What is `None`?** One special value that means "nothing here". Check it with `is None`.
4. **Why does `0.1 + 0.2 == 0.3` give `False`?** Floats are stored in binary, and these decimals have no exact binary form.
5. **What does `except ValueError` do that a plain `except` does not?** It catches only the error we expect, so other bugs stay visible.

## Next lesson

[Decisions and Loops](../06-decisions-and-loops/lesson.md): let the program choose and repeat.

## Official references

- <https://docs.python.org/3/library/stdtypes.html>
- <https://docs.python.org/3/tutorial/floatingpoint.html>
