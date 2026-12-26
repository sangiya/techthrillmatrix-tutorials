from money import apply_discount, subtotal


def make_receipt(items, percent=0):
    lines = []
    total = 0
    for name, price, quantity in items:
        amount = subtotal(price, quantity)
        lines.append(f"{name}: {amount}")
        total += amount
    lines.append(f"Total: {apply_discount(total, percent)}")
    return lines


if __name__ == "__main__":
    items = [("Pen", 20, 3), ("Book", 150, 2)]
    for line in make_receipt(items, percent=10):
        print(line)
