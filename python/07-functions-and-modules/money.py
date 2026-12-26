def subtotal(price, quantity):
    return price * quantity


def apply_discount(amount, percent=0):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be 0 to 100")
    return round(amount - amount * percent / 100, 2)
