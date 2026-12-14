"""Check inputs before an action."""

def packing_checklist(items):
    if any(not item.strip() for item in items):
        raise ValueError('Every item needs a name')
    return [f'[ ] {item.strip()}' for item in items]


if __name__ == "__main__":
    print(packing_checklist(['notebook', ' pen ']))
