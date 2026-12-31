import unittest

from todo import add_task, finish_task


class TodoTest(unittest.TestCase):
    def test_new_task_is_open(self):
        tasks = []
        add_task(tasks, "Buy milk")
        self.assertEqual(tasks, [("Buy milk", False)])

    def test_extra_spaces_go(self):
        tasks = []
        add_task(tasks, "  Call Ben ")
        self.assertEqual(tasks, [("Call Ben", False)])

    def test_empty_title_is_wrong(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")

    def test_only_one_task_is_finished(self):
        tasks = [("Buy milk", False), ("Call Ben", False)]
        finish_task(tasks, 2)
        self.assertEqual(tasks[0], ("Buy milk", False))
        self.assertEqual(tasks[1], ("Call Ben", True))

    def test_number_zero_is_wrong(self):
        with self.assertRaises(ValueError):
            finish_task([("Buy milk", False)], 0)

    def test_number_too_big_is_wrong(self):
        with self.assertRaises(ValueError):
            finish_task([("Buy milk", False)], 2)


if __name__ == "__main__":
    unittest.main()
