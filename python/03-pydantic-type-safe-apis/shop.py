from pydantic import ValidationError
from order import Order


def check(data):
    try:
        order = Order.model_validate(data)
    except ValidationError as error:
        return problems(error)
    return [f"OK, total {order.total()}"]


def problems(error):
    lines = []
    for item in error.errors():
        field = item["loc"][0]
        lines.append(f"{field}: {item['type']}")
    return lines


if __name__ == "__main__":
    good = {"item": "Pen", "quantity": 3, "price": 20}
    bad = {"item": "", "quantity": "three", "price": -5}
    for data in [good, bad]:
        print(check(data))
