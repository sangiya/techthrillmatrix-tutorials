import unittest

from marks_report import count_passes, countdown, grade


class MarksReportTest(unittest.TestCase):
    def test_grade_limits(self):
        self.assertEqual(grade(75), "A")
        self.assertEqual(grade(74), "Pass")
        self.assertEqual(grade(50), "Pass")
        self.assertEqual(grade(49), "Try again")

    def test_invalid_marks(self):
        self.assertEqual(grade(-1), "Invalid")
        self.assertEqual(grade(101), "Invalid")

    def test_count_passes(self):
        self.assertEqual(count_passes([82, 45, 67, 30, 91]), 3)
        self.assertEqual(count_passes([]), 0)

    def test_countdown(self):
        self.assertEqual(countdown(3), [3, 2, 1])
        self.assertEqual(countdown(0), [])


if __name__ == "__main__":
    unittest.main()
