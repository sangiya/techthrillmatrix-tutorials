# Python Data Checks with Pydantic

Stop wrong input before it enters your program.

- [Study notes, setup, practice and interview questions](./lesson.md)
- [`types_only.py`](./types_only.py): why type hints are not enough
- [`order.py`](./order.py) and [`shop.py`](./shop.py): the model and the check
- [`from_json.py`](./from_json.py): read an order from JSON
- [`test_shop.py`](./test_shop.py)

Run the tests from this folder:

```bash
python -m pip install pydantic
python -m unittest -v
```

## Official References

- https://docs.pydantic.dev/latest/
- https://docs.python.org/3/library/typing.html
