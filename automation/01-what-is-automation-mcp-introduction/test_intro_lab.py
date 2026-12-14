import unittest

from intro_lab import packing_checklist


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(packing_checklist(['notebook', ' pen ']), ['[ ] notebook', '[ ] pen'])

    def test_second_case(self):
        with self.assertRaisesRegex(ValueError, 'Every item needs a name'):
            packing_checklist([' '])
