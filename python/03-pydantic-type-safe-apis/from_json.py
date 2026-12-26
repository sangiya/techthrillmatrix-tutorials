from order import Order

text = '{"item": "Pen", "quantity": 3, "price": 20}'
order = Order.model_validate_json(text)
print(order.item)
print(order.total())
