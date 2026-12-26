# Python Async, Threads and Processes

Make a program wait for many things at the same time. Load three parts of a dashboard in 1 second instead of 3.

## What you will learn

- What `async`, `await` and `asyncio.gather` do
- How to limit the number of jobs and stop a slow job
- When to use async, threads or processes

## Setup

You need Python 3.11 or newer. Nothing else must be installed, because `asyncio` comes with Python.

| Computer | Install Python | Check |
| --- | --- | --- |
| Windows | `winget install -e 9NQ7512CXL7T` | `python --version` |
| macOS | `brew install python` | `python3 --version` |
| Ubuntu | `sudo apt install python3` | `python3 --version` |

Official pages: <https://www.python.org/downloads/> and <https://docs.python.org/3/library/asyncio.html>

Create a folder named `dashboard`, and put the files of this lesson in it.

## Theory

Think of a cook. The coffee needs one minute. A good cook does not stand and look at it. The cook starts the toast.

- `async def` makes a function that can pause.
- `await` means: wait here, and let other work run.
- The **event loop** is the cook. It moves to another job when one job waits.
- `asyncio.run()` starts the event loop.

Which one should you use?

| The work | Use |
| --- | --- |
| Many jobs that wait for the network | async |
| An old library that waits and has no async | threads |
| Heavy calculation | processes |

`coffee.py` is the smallest example.

```python
import asyncio


async def make_coffee():
    print("Start the coffee")
    await asyncio.sleep(1)
    print("Coffee is ready")


asyncio.run(make_coffee())
```

## Code

`loader.py` has four small functions.

- **`load`** waits, like a website does, and returns a text.
- **`one_by_one`** waits for each job before it starts the next.
- **`together`** gives all jobs to `gather`. They wait at the same time.
- **`limited`** uses a `Semaphore`. Only two jobs run at once, so you do not send too many requests.
- **`load_or_stop`** uses `wait_for` to stop a job that is too slow.

`dashboard.py` measures the time of both ways. `report.py` runs an old, blocking function in a thread with `asyncio.to_thread`.

## Run it

```text
$ python dashboard.py
['Weather ready', 'News ready', 'Prices ready']
3 seconds
['Weather ready', 'News ready', 'Prices ready']
1 seconds
```

## Test it

```text
$ python -m unittest test_loader
Ran 5 tests
OK
```

The tests check that both ways give the same results, that `together` is faster, that the order stays the same, that a slow job stops, and that an empty list works.

## Common mistakes

- **Using `time.sleep` in async code.** It stops every job. Use `await asyncio.sleep`.
- **Forgetting `await`.** `load("News")` alone does not run. Python shows the warning "coroutine was never awaited".
- **Starting thousands of jobs at once.** The other server can block you. Use a `Semaphore`.
- **Using async for heavy calculation.** A calculation never waits, so async does not make it faster.

## Practice

1. Add a fourth part, `Sports`, to the dashboard. How many seconds does `together` need?
2. Load six parts, with a limit of three. How many seconds does it need?
3. Load `News` with `seconds=3` and a limit of 1 second. What does your program print?

## Solutions

1. Still 1 second. All four jobs wait at the same time.
2. 2 seconds. Three jobs run first, then the other three.

```python
names = ["A", "B", "C", "D", "E", "F"]
print(asyncio.run(limited(names, limit=3)))
```

3. It prints `News is too slow`.

```python
print(asyncio.run(load_or_stop("News", 3, 1)))
```

## Interview questions

**What is the difference between concurrency and parallelism?**
Concurrency means many jobs make progress in the same time. Parallelism means many jobs run at the same moment, on more than one CPU core.

**What does `await` do?**
It pauses this function until the result is ready. The event loop runs other jobs in that time.

**Why does async not speed up heavy calculation?**
Async saves waiting time. A calculation does not wait. Use processes to use more CPU cores.

**What happens to the results of `gather`?**
They come back in the same order as the jobs, even when a later job finishes first.

**What is the GIL?**
A lock in standard Python. It lets one thread run Python code at a time. That is why threads help with waiting, but not with heavy Python calculation.

## Next lesson

[Data checks with Pydantic](../03-pydantic-type-safe-apis/lesson.md): stop wrong input before it enters your program.

## Extra

`async_benchmark.py` is a second example that measures the time in milliseconds.
