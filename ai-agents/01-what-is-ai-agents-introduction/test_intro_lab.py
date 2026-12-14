import unittest

from intro_lab import run_tool


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(run_tool('count_words', 'write a report'), 3)

    def test_second_case(self):
        with self.assertRaisesRegex(ValueError, 'Tool is not approved'):
            run_tool('send_email', 'hello')
