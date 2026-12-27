stock = {"pizza": 5}


def take(product):
    stock[product] -= 1
    return stock[product]


def order(product):
    left = take(product)     # a normal function call
    return f"order OK, {left} left"


if __name__ == "__main__":
    print(order("pizza"))
