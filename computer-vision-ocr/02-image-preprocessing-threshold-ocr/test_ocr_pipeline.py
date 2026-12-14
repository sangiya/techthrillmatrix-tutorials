import unittest

from ocr_pipeline import (
    adaptive_mean_threshold,
    character_error_rate,
    connected_components_boxes,
    global_threshold,
    rgb_to_gray,
)


class TestOcrPipeline(unittest.TestCase):
    def test_adaptive_threshold_separates_both_lit_and_shadowed_glyphs(self) -> None:
        scan = [
            [230, 230, 230, 230, 85, 85, 85, 85],
            [230, 125, 230, 230, 85, 20, 20, 85],
            [230, 125, 230, 230, 85, 85, 20, 85],
            [230, 230, 230, 230, 85, 85, 85, 85],
        ]
        g_boxes = connected_components_boxes(global_threshold(scan, cutoff=110))
        a_boxes = connected_components_boxes(adaptive_mean_threshold(scan, radius=1, c_offset=20))
        self.assertEqual(len(g_boxes), 1)  # global cutoff merges shadowed background!
        self.assertEqual(len(a_boxes), 2)  # both glyphs isolated cleanly

    def test_rgb_luminance_and_cer_metric(self) -> None:
        gray = rgb_to_gray([[(255, 255, 255), (0, 0, 0)]])
        self.assertEqual(gray, [[255, 0]])
        self.assertEqual(character_error_rate("ABC123", "ABC123"), 0.0)
        self.assertEqual(character_error_rate("ABC123", "ABC923"), round(1 / 6, 4))


if __name__ == "__main__":
    unittest.main()
