import unittest

from intro_lab import available_titles


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(available_titles([('Rain', 1), ('Sun', 0)]), ['Rain'])

    def test_second_case(self):
        self.assertEqual(available_titles([('Sun', 0)]), [])
