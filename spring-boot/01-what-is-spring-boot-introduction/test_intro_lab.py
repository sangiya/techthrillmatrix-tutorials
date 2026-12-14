import unittest

from intro_lab import handle_order


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(handle_order(2), (200, 10))

    def test_second_case(self):
        self.assertEqual(handle_order(0), (400, 'Choose at least one book'))
