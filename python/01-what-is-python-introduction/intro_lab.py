"""Calculate a shopping total."""

def total_cost(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('Use nonnegative values')
    return price * quantity


if __name__ == "__main__":
    print(total_cost(4, 3))
