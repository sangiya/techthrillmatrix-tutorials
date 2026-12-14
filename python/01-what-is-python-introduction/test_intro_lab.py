import unittest

from intro_lab import total_cost


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(total_cost(4, 3), 12)

    def test_second_case(self):
        with self.assertRaisesRegex(ValueError, 'Use nonnegative values'):
            total_cost(4, -1)
