import unittest

from intro_lab import get_order


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(get_order(7), (200, {'item': 'notebook', 'state': 'ready'}))

    def test_second_case(self):
        self.assertEqual(get_order(8), (404, {'error': 'order not found'}))
