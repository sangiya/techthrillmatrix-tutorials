from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from intro_lab import first_checkpoint


class FirstCheckpointTest(unittest.TestCase):
    def test_stages_report_and_saves_named_checkpoint(self):
        with TemporaryDirectory() as practice:
            staged, checkpoint = first_checkpoint(Path(practice))
        self.assertEqual(staged, "A\treport.txt")
        self.assertEqual(checkpoint, "Save first draft")

    def test_refuses_to_use_a_folder_with_existing_work(self):
        with TemporaryDirectory() as practice:
            folder = Path(practice)
            (folder / "existing.txt").touch()
            with self.assertRaisesRegex(ValueError, "empty practice folder"):
                first_checkpoint(folder)
