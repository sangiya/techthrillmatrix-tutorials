# Python Lists and Tuples

Build a small to-do list. Add tasks, finish a task and show all of them.

## What you will learn

- How to add, change, find and remove items in a list
- When to use a tuple instead of a list
- Why two names can mean the same list

## Setup

If Python is not on your computer yet, install it first.

| System | Install | Check |
| --- | --- | --- |
| Windows | `winget install -e 9NQ7512CXL7T` | `python --version` |
| macOS | `brew install python` | `python3 --version` |
| Ubuntu | `sudo apt install python3` | `python3 --version` |

Make a folder for this lesson and open it in VS Code. On macOS and Ubuntu write `python3` where these notes say `python`.

## Theory

- A **list** keeps items in order: `["tea", "milk", "rice"]`. The first position is 0, and `items[-1]` is the last item.
- `append` adds an item at the end. `remove` takes out an item by its value. `pop` takes out the last item, or the item at a position, and returns it. `sort` puts the items in order.
- `b = a` does not copy a list. Both names mean the same list. `a.copy()` makes a new one.
- A **tuple** looks like a list with round brackets, but you cannot change it. Use it for values that belong together.
- `x, y = point` gives each part of a tuple a name. This is called **unpacking**.

### Try the small examples

`lists.py` prints `['mango']` and `cherry`.

```python
fruits = ["apple", "banana"]
fruits.append("cherry")
fruits[0] = "mango"
fruits.remove("banana")
last = fruits.pop()

print(fruits)
print(last)
```

`tuples.py` prints 4, 7 and 2.

```python
point = (4, 7)
x, y = point

print(x)
print(y)
print(len(point))
```

## Code

`todo.py`

```python
def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("title is empty")
    tasks.append((title, False))


def finish_task(tasks, number):
    if number < 1 or number > len(tasks):
        raise ValueError("no such task")
    title, done = tasks[number - 1]
    tasks[number - 1] = (title, True)


def show(tasks):
    for number, task in enumerate(tasks, 1):
        title, done = task
        mark = "x" if done else " "
        print(f"{number}. [{mark}] {title}")


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Buy milk")
    add_task(tasks, " Call Ben ")
    add_task(tasks, "Read a book")
    finish_task(tasks, 2)
    show(tasks)
```

- **`tasks.append((title, False))`:** the inside brackets make one tuple. `False` means not done yet.
- **`number - 1`:** people count from 1, but Python counts from 0.
- **`tasks[number - 1] = (title, True)`:** a tuple cannot change, so a new tuple goes into the same place in the list.
- **`enumerate(tasks, 1)`:** counts the tasks for us and starts at 1.

## Run it

```text
$ python todo.py
1. [ ] Buy milk
2. [x] Call Ben
3. [ ] Read a book
```

## Test it

```text
$ python -m unittest
Ran 6 tests
OK
```

## Common mistakes

- **`result = numbers.sort()`.** `sort` changes the list and returns `None`. Use `sorted(numbers)` for a new list.
- **A tuple with one part.** `(5)` is just a number. `(5,)` is a tuple.
- **Removing items while you loop over the same list.** Python can jump over an item. Make a new list instead.
- **`b = a` as a copy.** Use `b = a.copy()`.

## Practice

1. From `[70, 45, 90]`, keep only marks of 50 or more.
2. Write a function that returns the lowest and the highest number.
3. Add a function `count_open(tasks)` that counts the tasks that are not done.

## Solutions

```python
# 1
marks = [70, 45, 90]
good = []
for mark in marks:
    if mark >= 50:
        good.append(mark)
print(good)  # [70, 90]

# 2
def low_high(numbers):
    return min(numbers), max(numbers)

low, high = low_high([5, 2, 9])
print(low, high)  # 2 9

# 3
def count_open(tasks):
    count = 0
    for title, done in tasks:
        if not done:
            count += 1
    return count
```

## Interview questions

1. **What is the difference between a list and a tuple?** A list can change. A tuple cannot.
2. **Does `b = a` copy a list?** No. Both names mean the same list. `a.copy()` makes a new list.
3. **What is the difference between `remove` and `pop`?** `remove` takes a value. `pop` takes a position, or the last item, and returns it.

## Next lesson

Dictionaries and sets: build a phone book.

## Official references

- <https://docs.python.org/3/tutorial/introduction.html#lists>
- <https://docs.python.org/3/tutorial/datastructures.html>
- <https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range>
