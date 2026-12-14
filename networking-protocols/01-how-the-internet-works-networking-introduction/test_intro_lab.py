import unittest

from intro_lab import host_and_path


class IntroLabTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(host_and_path('https://example.com/notes'), ('example.com', '/notes'))

    def test_second_case(self):
        self.assertEqual(host_and_path('https://example.com'), ('example.com', '/'))
