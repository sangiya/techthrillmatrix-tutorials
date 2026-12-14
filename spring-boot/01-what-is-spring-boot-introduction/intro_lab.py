"""Separate the request handler from the order rule."""

def order_total(quantity):
    return quantity * 5


def handle_order(quantity):
    if quantity < 1:
        return 400, 'Choose at least one book'
    return 200, order_total(quantity)


if __name__ == "__main__":
    print(handle_order(2))
