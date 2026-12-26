import unittest
from shop import check


def order(**changes):
    return {"item": "Pen", "quantity": 3, "price": 20, **changes}


class ShopTests(unittest.TestCase):
    def test_good_order(self):
        self.assertEqual(check(order()), ["OK, total 60"])

    def test_quantity_limits(self):
        self.assertEqual(check(order(quantity=1)), ["OK, total 20"])
        self.assertEqual(check(order(quantity=100)), ["OK, total 2000"])
        self.assertEqual(len(check(order(quantity=0))), 1)
        self.assertEqual(len(check(order(quantity=101))), 1)

    def test_true_is_not_a_number(self):
        result = check(order(quantity=True))
        self.assertEqual(result, ["quantity: int_type"])

    def test_extra_field_is_refused(self):
        result = check(order(admin=True))
        self.assertEqual(result, ["admin: extra_forbidden"])

    def test_all_problems_come_together(self):
        self.assertEqual(len(check({})), 3)


if __name__ == "__main__":
    unittest.main()
