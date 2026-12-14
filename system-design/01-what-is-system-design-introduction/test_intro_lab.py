import unittest

from intro_lab import daily_page_requests


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(daily_page_requests(100, 5), 500)

    def test_second_case(self):
        self.assertEqual(daily_page_requests(0, 5), 0)
