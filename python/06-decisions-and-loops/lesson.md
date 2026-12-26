# Python Decisions and Loops

Use `if` to choose and loops to repeat. Build a marks report for a class.

## What you will learn

- How `if` picks one path
- When to use `for` and when to use `while`
- How to test the limits where bugs hide

## Setup

Finish [Variables, Types and Input](../05-variables-types-and-input/lesson.md) first. Create `marks_report.py` in your `python-course` folder.

## Theory

- `if` runs its block only when the condition is `True`.
- `for` repeats once for each item. Use it when you have a list.
- `while` repeats as long as a condition is `True`. Use it when you do not know how many times.
- The spaces at the start of a line show which lines belong to the block. Use four.

| Sign | Meaning |
| --- | --- |
| `==` | equal |
| `!=` | not equal |
| `>=` | greater than or equal |
| `and`, `or`, `not` | join or reverse conditions |

### Try the small examples

`choose.py` makes one decision.

```python
mark = 82
if mark >= 50:
    print("Pass")
else:
    print("Try again")
```

`compare.py` asks four questions. It prints `True`, `True`, `True` and `False`.

```python
print(5 == 5)  # equal
print(5 != 3)  # not equal
print(5 >= 5)  # greater or equal
print(5 > 3 and 5 > 9)  # both
```

`repeat.py` greets each name in the list.

```python
for name in ["Asha", "Ben", "Chen"]:
    print("Hello", name)
```

`count_down.py` prints 3, 2, 1 and Go!

```python
start = 3
while start > 0:
    print(start)
    start -= 1
print("Go!")
```

## Code

`marks_report.py`

```python
def grade(mark):
    if mark < 0 or mark > 100:
        return "Invalid"
    if mark >= 75:
        return "A"
    if mark >= 50:
        return "Pass"
    return "Try again"


def count_passes(marks):
    passes = 0
    for mark in marks:
        if 50 <= mark <= 100:
            passes += 1
    return passes


def countdown(start):
    numbers = []
    while start > 0:
        numbers.append(start)
        start -= 1
    return numbers


if __name__ == "__main__":
    marks = [82, 45, 67, 30, 91]
    for mark in marks:
        print(mark, grade(mark))
    print("Passes:", count_passes(marks))
    print("Countdown:", countdown(3))
```

- **Lines 2-3:** Reject bad input first.
- **Lines 4-8:** Order matters. The highest limit comes first, and `return` leaves the function.
- **Lines 12-15:** Start at zero, look at each mark, and add one for each pass.
- **Line 22:** `start` gets smaller each time. Without this line the loop never ends.

## Run it

```text
$ python marks_report.py
82 A
45 Try again
67 Pass
30 Try again
91 A
Passes: 3
Countdown: [3, 2, 1]
```

## Test it

```text
$ python -m unittest
Ran 4 tests
OK
```

The tests use 75, 74, 50 and 49. Most mistakes in conditions are exactly at the limit, so always test both sides of it.

## Common mistakes

- **Wrong order.** If `mark >= 50` comes first, 91 becomes `Pass` and never reaches `A`.
- **A loop that never ends.** Something in a `while` condition must change inside the loop. Press `Ctrl+C` to stop it.
- **`return` with too many spaces.** Inside the loop, it stops after the first mark.
- **Changing a list while looping over it.** Items get skipped. Build a new list.

## Practice

1. Add grade `B` for marks from 65 to 74.
2. Print the numbers 1 to 20, but print `Fizz` for multiples of 3.
3. Write `average(marks)`. An empty list should give 0.
4. Write tests for exercises 1 and 3.

## Solutions

```python
# 1: after the check for A
if mark >= 65:
    return "B"

# 2
for number in range(1, 21):
    print("Fizz" if number % 3 == 0 else number)

# 3
def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

# 4
def test_b_grade(self):
    self.assertEqual(grade(65), "B")
    self.assertEqual(grade(64), "Pass")

def test_average(self):
    self.assertEqual(average([50, 100]), 75)
    self.assertEqual(average([]), 0)
```

## Interview questions

1. **What is the difference between `break` and `continue`?** `break` ends the loop. `continue` skips to the next round.
2. **What numbers does `range(1, 5)` give?** 1, 2, 3 and 4. The end is not included.
3. **Which values count as `False` in an `if`?** `False`, `None`, zero, and empty things such as `""`, `[]` and `{}`.
4. **What does `else` on a loop do?** It runs when the loop finishes without `break`.
5. **How long does `count_passes` take for a list twice as long?** About twice as long. It looks at each mark once, which is O(n).

## Next lesson

Functions and modules: split a program into clean, reusable files.

## Official references

- <https://docs.python.org/3/tutorial/controlflow.html>
