import unittest

from intro_lab import ticket_price


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(ticket_price(12), 5)

    def test_second_case(self):
        self.assertEqual(ticket_price(13), 10)
