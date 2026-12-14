"""Look up an order."""

def get_order(order_id):
    order = {7: {'item': 'notebook', 'state': 'ready'}}.get(order_id)
    if order is None:
        return 404, {'error': 'order not found'}
    return 200, order


if __name__ == "__main__":
    print(get_order(7))
