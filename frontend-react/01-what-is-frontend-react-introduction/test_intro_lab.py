import unittest

from intro_lab import mark_bought


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(mark_bought({'bread': False, 'milk': False}, 'bread'), {'bread': True, 'milk': False})

    def test_second_case(self):
        self.assertEqual(mark_bought({'bread': True}, 'milk'), {'bread': True})
