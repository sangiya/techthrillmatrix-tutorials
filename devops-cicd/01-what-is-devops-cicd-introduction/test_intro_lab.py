import unittest

from intro_lab import can_package


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(can_package({'build': True, 'tests': True}), True)

    def test_second_case(self):
        self.assertEqual(can_package({'build': True}), False)
