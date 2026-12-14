import unittest

from intro_lab import may_edit_grades


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(may_edit_grades('teacher'), True)

    def test_second_case(self):
        self.assertEqual(may_edit_grades('student'), False)
