import unittest

from intro_lab import trace_messages


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(trace_messages([('r1', 'start'), ('r2', 'start'), ('r1', 'finish')], 'r1'), ['start', 'finish'])

    def test_second_case(self):
        self.assertEqual(trace_messages([], 'r1'), [])
