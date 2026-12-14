import unittest

from intro_lab import replica_difference


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(replica_difference(3, 2), 1)

    def test_second_case(self):
        self.assertEqual(replica_difference(2, 3), -1)
