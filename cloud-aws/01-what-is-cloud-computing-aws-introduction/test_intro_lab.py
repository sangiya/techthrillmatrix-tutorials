import unittest

from intro_lab import read_object


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(read_object({'reports/monday.txt': 'Draft'}, 'reports/monday.txt'), 'Draft')

    def test_second_case(self):
        with self.assertRaises(KeyError):
            read_object({}, 'missing.txt')
