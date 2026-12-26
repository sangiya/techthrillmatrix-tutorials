import unittest

from greeting import make_greeting


class GreetingTest(unittest.TestCase):
    def test_normal_name(self):
        self.assertEqual(make_greeting("Nila"), "Hello, Nila! Welcome to Python.")

    def test_extra_spaces(self):
        self.assertEqual(make_greeting("  Nila  "), "Hello, Nila! Welcome to Python.")

    def test_empty_name(self):
        self.assertEqual(make_greeting("   "), "Please type your name.")


if __name__ == "__main__":
    unittest.main()
