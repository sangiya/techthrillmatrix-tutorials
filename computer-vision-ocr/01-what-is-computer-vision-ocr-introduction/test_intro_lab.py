import unittest

from intro_lab import receipt_lines


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(receipt_lines('Notebook   2.50\n\nPen  1.00'), ['Notebook 2.50', 'Pen 1.00'])

    def test_second_case(self):
        self.assertEqual(receipt_lines('\n '), [])
