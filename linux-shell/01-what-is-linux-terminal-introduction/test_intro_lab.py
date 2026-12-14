import unittest

from intro_lab import count_ready


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(count_ready(['ready: notes', 'draft: lab', 'ready: quiz']), 2)

    def test_second_case(self):
        self.assertEqual(count_ready(['draft: lab']), 0)
