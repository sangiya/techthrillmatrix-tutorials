"""Update the state of a shopping list."""

def mark_bought(items, selected):
    return {item: bought or item == selected for item, bought in items.items()}


if __name__ == "__main__":
    print(mark_bought({'bread': False, 'milk': False}, 'bread'))
