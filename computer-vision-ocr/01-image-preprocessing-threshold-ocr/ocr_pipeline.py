"""Computer Vision OCR Preprocessing: Adaptive Thresholding, Segmentation & CER.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations


def rgb_to_gray(rgb_grid: list[list[tuple[int, int, int]]]) -> list[list[int]]:
    """Rec.601 luminance grayscale conversion."""
    return [
        [round(0.299 * r + 0.587 * g + 0.114 * b) for (r, g, b) in row]
        for row in rgb_grid
    ]


def global_threshold(gray: list[list[int]], cutoff: int = 128) -> list[list[int]]:
    """Binary 1=ink, 0=paper via single global cutoff (fails under shadows)."""
    return [[1 if px < cutoff else 0 for px in row] for row in gray]


def adaptive_mean_threshold(gray: list[list[int]], radius: int = 1, c_offset: int = 12) -> list[list[int]]:
    """Local window thresholding robust to uneven scanner shadows."""
    h = len(gray)
    w = len(gray[0]) if h else 0
    out: list[list[int]] = []
    for y in range(h):
        row_out: list[int] = []
        for x in range(w):
            vals = [
                gray[ny][nx]
                for ny in range(max(0, y - radius), min(h, y + radius + 1))
                for nx in range(max(0, x - radius), min(w, x + radius + 1))
            ]
            local_mean = sum(vals) / len(vals)
            row_out.append(1 if gray[y][x] < (local_mean - c_offset) else 0)
        out.append(row_out)
    return out


def connected_components_boxes(binary: list[list[int]]) -> list[tuple[int, int, int, int]]:
    """4-connected component bounding boxes (min_x, min_y, max_x, max_y) sorted left-to-right."""
    h = len(binary)
    w = len(binary[0]) if h else 0
    seen = [[False] * w for _ in range(h)]
    boxes: list[tuple[int, int, int, int]] = []
    for y in range(h):
        for x in range(w):
            if binary[y][x] != 1 or seen[y][x]:
                continue
            stack = [(y, x)]
            seen[y][x] = True
            min_x = max_x = x
            min_y = max_y = y
            while stack:
                cy, cx = stack.pop()
                min_x, max_x = min(min_x, cx), max(max_x, cx)
                min_y, max_y = min(min_y, cy), max(max_y, cy)
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < h and 0 <= nx < w and not seen[ny][nx] and binary[ny][nx] == 1:
                        seen[ny][nx] = True
                        stack.append((ny, nx))
            boxes.append((min_x, min_y, max_x, max_y))
    return sorted(boxes, key=lambda b: b[0])


def character_error_rate(reference: str, hypothesis: str) -> float:
    """Levenshtein edit distance normalized by reference length."""
    if not reference:
        return 0.0 if not hypothesis else 1.0
    dp = list(range(len(hypothesis) + 1))
    for i, rc in enumerate(reference, 1):
        prev = dp[0]
        dp[0] = i
        for j, hc in enumerate(hypothesis, 1):
            cost = 0 if rc == hc else 1
            nxt = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
            prev = dp[j]
            dp[j] = nxt
    return round(dp[-1] / len(reference), 4)


if __name__ == "__main__":
    # Lit paper on left (bg=235, ink=120) + shadowed paper on right (bg=90, ink=25)
    shadowed_scan = [
        [235, 235, 235, 235, 90, 90, 90, 90],
        [235, 120, 235, 235, 90, 25, 25, 90],
        [235, 120, 235, 235, 90, 90, 25, 90],
        [235, 235, 235, 235, 90, 90, 90, 90],
    ]
    g_bin = global_threshold(shadowed_scan, cutoff=110)
    a_bin = adaptive_mean_threshold(shadowed_scan, radius=1, c_offset=20)
    print("global_boxes_under_shadow:", connected_components_boxes(g_bin))
    print("adaptive_boxes_under_shadow:", connected_components_boxes(a_bin))
    print("cer_raw:", character_error_rate("INV-2048", "INV-2O4B"))
    print("cer_preprocessed:", character_error_rate("INV-2048", "INV-2048"))
