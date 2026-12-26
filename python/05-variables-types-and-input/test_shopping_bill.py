import unittest

from shopping_bill import bill_total, read_number


class ShoppingBillTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(bill_total(120, 3), 360)

    def test_discount(self):
        self.assertEqual(bill_total(100, 2, 10), 180)

    def test_number_text_becomes_number(self):
        self.assertEqual(read_number("12.5"), 12.5)

    def test_wrong_text_gives_none(self):
        self.assertIsNone(read_number("ten"))


if __name__ == "__main__":
    unittest.main()
