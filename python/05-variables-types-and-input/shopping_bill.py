def bill_total(price, quantity, discount_percent=0):
    subtotal = price * quantity
    discount = subtotal * discount_percent / 100
    return round(subtotal - discount, 2)


def read_number(text):
    try:
        return float(text)
    except ValueError:
        return None


if __name__ == "__main__":
    item = input("Item name: ")
    price = read_number(input("Price: "))
    quantity = read_number(input("Quantity: "))
    if price is None or quantity is None:
        print("Price and quantity must be numbers.")
    else:
        print(f"{item}: {bill_total(price, quantity)}")
