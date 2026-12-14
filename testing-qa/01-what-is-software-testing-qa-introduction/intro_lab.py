"""Test the edge of a ticket rule."""

def ticket_price(age):
    if age < 0:
        raise ValueError('Age must be nonnegative')
    return 5 if age <= 12 else 10


if __name__ == "__main__":
    print(ticket_price(12))
