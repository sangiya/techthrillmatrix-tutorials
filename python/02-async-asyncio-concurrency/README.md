# Python Async, Threads and Processes

Load three parts of a dashboard in 1 second instead of 3.

- [Study notes, practice and interview questions](./lesson.md)
- [`coffee.py`](./coffee.py): the smallest async program
- [`loader.py`](./loader.py) and [`dashboard.py`](./dashboard.py): the main program
- [`report.py`](./report.py): an old, blocking function in a thread
- [`test_loader.py`](./test_loader.py)

You need Python 3.11 or newer. Run the tests from this folder:

```bash
python -m unittest -v
```

## Official References

- https://docs.python.org/3/library/asyncio.html
- https://docs.python.org/3/library/asyncio-task.html
