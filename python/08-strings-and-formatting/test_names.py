import unittest

from names import clean_name, clean_names


class NamesTest(unittest.TestCase):
    def test_normal_name_stays(self):
        self.assertEqual(clean_name("Asha Perera"), "Asha Perera")

    def test_extra_spaces_go(self):
        name = clean_name("  asha   perera ")
        self.assertEqual(name, "Asha Perera")

    def test_capital_letters(self):
        self.assertEqual(clean_name("BEN SILVA"), "Ben Silva")

    def test_only_spaces_becomes_empty(self):
        self.assertEqual(clean_name("   "), "")

    def test_same_name_once(self):
        self.assertEqual(clean_names(["asha", " ASHA "]), ["Asha"])

    def test_empty_names_are_left_out(self):
        self.assertEqual(clean_names(["", "  ", "ben"]), ["Ben"])


if __name__ == "__main__":
    unittest.main()
