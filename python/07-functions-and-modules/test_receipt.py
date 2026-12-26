import unittest

from money import apply_discount, subtotal
from receipt import make_receipt


class ReceiptTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(20, 3), 60)

    def test_discount_is_optional(self):
        self.assertEqual(apply_discount(200), 200)
        self.assertEqual(apply_discount(200, 25), 150)

    def test_wrong_percent_is_refused(self):
        with self.assertRaises(ValueError):
            apply_discount(200, 101)

    def test_receipt(self):
        lines = make_receipt([("Pen", 20, 3)], percent=10)
        self.assertEqual(lines, ["Pen: 60", "Total: 54.0"])

    def test_empty_receipt(self):
        self.assertEqual(make_receipt([]), ["Total: 0.0"])


if __name__ == "__main__":
    unittest.main()
