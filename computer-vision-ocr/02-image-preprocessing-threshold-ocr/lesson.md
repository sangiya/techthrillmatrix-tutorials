# Computer Vision OCR Preprocessing: Adaptive Thresholding & CER — Full Instructor Narration & Production Script

- **Lesson ID:** `computer-vision-ocr-01-image-preprocessing-threshold-ocr`
- **Academy Category #14:** Computer vision and biometrics (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** ai-agents/03-rag-vector-search-python

## Long Tutorial Spoken Script

### 00:00 Why Phone Camera Shadows Destroy Raw OCR Accuracy
Throw an un-preprocessed smartphone photo of a shadowed invoice or receipt directly into an OCR engine and Character Error Rate skyrockets—dropping digits or turning whole shaded corners into solid black blobs! Why do global brightness cutoffs fail so badly under uneven desk lighting? Today inside ocr_pipeline.py, we implement Rec.601 luminance grayscale, adaptive local-window binarization, connected-component character segmentation, and Levenshtein Character Error Rate scoring cleanly in zero-dependency Python.

### 00:48 Production Document OCR Preprocessing Architecture
Observe the exact multi-stage computer vision pipeline running BEFORE OCR text decoding touches pixels. Stage one converts noisy RGB channels using human perceptual Rec.601 luminance weights (green weighted heaviest at zero-point-five-eight-seven!). Stage two computes local mean illumination around every pixel so crisp dark ink pops cleanly off both bright daylight paper AND heavy hand shadows! Stage three extracts connected-component bounding boxes, and stage four evaluates Word and Character Error Rate against ground truth.

### 01:42 Why Single Global Thresholds Fail Under Desk Shadows
Look closely at what happens when half a scanned receipt sits in bright sunlight (paper gray 235, ink gray 120) while the right half sits in a dark shadow (paper gray 90, ink gray 25)! A single global threshold cutoff of 110 completely MISSES the faint ink on the bright side (120 sits above 110!) AND turns the ENTIRE shadowed paper background black (90 sits below 110!). Adaptive local thresholding compares every pixel only to its local neighbors minus offset C, isolating BOTH glyphs cleanly!

### 02:38 Implementing Luminance & Adaptive Mean Thresholding
Inspect rgb_to_gray, adaptive_mean_threshold, and connected_components_boxes inside ocr_pipeline.py. Running python ocr_pipeline.py on our two-tone shadowed receipt proves the contrast immediately: global_boxes_under_shadow returns ONLY ONE giant merged smudge box spanning columns four through seven, completely erasing the left glyph! Meanwhile adaptive_boxes_under_shadow isolates BOTH distinct characters accurately—columns one and columns four-to-six—and CER drops from zero-point-two-five down to zero!

### 03:35 Connected-Component Glyph Segmentation & Reading-Order Sort
Once adaptive thresholding outputs a clean binary matrix of ones and zeros, connected_components_boxes runs iterative 4-connected depth-first flood-fill across ink pixels. Why iterative stack traversal instead of deep Python recursion? Because high-resolution 300-DPI scans of long lines or dark borders can easily exceed Python's 1,000-frame recursion limit and crash with RecursionError! Finally, sorting detected boxes cleanly tracks left-to-right character boundaries.

### 04:30 Benchmarking OCR Quality Precisely With Levenshtein CER
Never evaluate OCR changes by squinting at three screenshots! Quantify every preprocessing tweak against labeled invoices using normalized Levenshtein Character Error Rate (CER). Look at character_error_rate: it computes minimum single-character insertions, deletions, and substitutions transforming hypothesis into reference divided by reference length. Confusing zero for letter O and eight for B inside eight-character INV-2048 scores zero-point-two-five CER; clean thresholding drives CER straight to zero!

### 05:26 Four Real-World Scan Killers: Low DPI, Perspective Skew & JPEG Blur
Beyond shadows, four classic document capture flaws ruin enterprise OCR accuracy. First, upscaling blurry 72-DPI phone thumbnails below 300 DPI misses decimal points; target ~30px glyph height. Second, even a five-degree rotated scan causes horizontal line-finders to slice lines diagonally—always deskew via projection profiles or Hough lines first. Third, avoid aggressive binary erosion that snaps thin hyphens into spaces!

### 06:18 Verifying Shadow Segmentation & CER Scoring via Tests
Examine test_ocr_pipeline.py testing our CV fundamentals cleanly without heavy C extensions. First, test_adaptive_threshold_separates_both_lit_and_shadowed_glyphs proves naive global thresholding collapses into one smudged box whereas adaptive mean produces exact length two isolating both characters. Second, test_rgb_luminance_and_cer_metric verifies exact grayscale boundary values and normalized edit distance cleanly across all 2 unit tests.

### 07:05 OCR Binarization & Engine Decision Matrix
Keep this computer vision decision guide ready when building document pipelines. For born-digital clean PDFs, NEVER rasterize and OCR at all—extract native embedded text vectors directly with near-zero errors! For flat well-lit flatbed scans, fast global Otsu thresholding suffices cleanly. For curved receipts, wrinkled shipping labels, or camera photos with shadows, apply local Sauvola or adaptive thresholding paired with deskew before neural recognition.

### 07:55 Top Computer Vision & OCR Engineering Interview Questions
Three sharp OCR architecture questions to master cleanly. Question one: why weight Green at zero-point-five-eight-seven inside RGB-to-grayscale conversion? Because human retinas hold far more green-sensitive cones—plain average degrades contrast on colored ink stamps! Question two: difference between CER and WER? Character Error Rate counts char edits per invoice ID cleanly, whereas one missing character makes Word Error Rate score 100% wrong! Question three: integral image trick? Computes O(1) arbitrary-radius local mean!

### 08:42 Scaling Local Mean Windows to 4K Scans in O(1) per Pixel
Think about performance when window radius grows from one pixel up to fifteen pixels across a 3000-by-4000 camera scan! Brute-force loops visit 961 neighbors per pixel—twelve billion iterations! Precomputing ONE 2D summed-area Integral Image pass turns EVERY window sum regardless of radius into four constant O(1) array lookups—running 100x faster on large documents!

### 08:52 Row Projection Profiles & Table Column Alignment Recovery
Reading isolated characters cleanly isn't enough on two-column invoices or bank statements—knowing WHICH price belongs to WHICH line item requires structural layout analysis! Computing horizontal row pixel-sum projection valleys slices dense tables into clean line bands first, while vertical gap clustering separates Quantity, Description, and Total columns before sending cropped crops into line-level neural recognizers.

### 09:18 Domain Guardrails: Confusion-Pair Correction & Checksum Verification
Even SOTA Vision-LLMs stumble occasionally on zero-versus-O or one-versus-I when reading faded thermal receipt fonts! Pair raw OCR hypotheses cleanly with domain structure checks: inside numeric invoice dates, currency totals, and tax IDs, restrict alphabets safely and validate double-entry arithmetic like subtotal plus tax equals invoice total—flagging mismatched low-confidence documents for instant human review rather than silent accounting corruption!

### 09:42 Versioning Preprocessing Pipelines Against a Shadowed Golden Set
Treat preprocessing thresholds and morphology kernels like mission-critical ML hyperparameters—never tweak c_offset or blur radius blindly for one bug without benchmarking against a hundred diverse noisy scans! Track p95 page latency alongside aggregate CER and exact field accuracy on bright flatbed scans, faded thermal ink, and skewed smartphone shots in CI before shipping!

### 09:20 Hands-On Computer Vision Challenge & Pipeline Checklist
Extend ocr_pipeline.py inside the tutorials repo as your hands-on challenge: upgrade adaptive_mean_threshold to compute an O(1) 2D integral summed-area table plus a minimum-area speckle filter discarding single-pixel dust before sorting boxes, and prove identical output on shadows cleanly with a new unit test! Always extract native PDF text first, defeat shadows adaptively, track Levenshtein CER, and subscribe to TechThrillMatrix for the next AI and engineering masterclass.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why Shadows Destroy OCR—And How Adaptive Thresholding Fixes It!
**Hook:** Phone camera shadow turning half your invoice into solid black garbage?
Global thresholding uses ONE brightness cutoff for the whole page—either blinding out faint ink in bright areas OR turning shaded paper into solid black! Adaptive local thresholding compares every pixel strictly against its local neighborhood mean, separating glyphs cleanly everywhere!

### Short 2: Why Grayscale Uses 59% Green Instead of Plain RGB Average!
**Hook:** Averaging (R + G + B) / 3 to make images grayscale?
Human vision is nearly twice as sensitive to green contrast as red or blue! Rec.601 luminance weights 0.299 Red, 0.587 Green, and 0.114 Blue—keeping dark text crisp against colored stamps and highlights instead of washing out edges.

### Short 3: Don't Guess OCR Quality—Score Exact Character Error Rate (CER)!
**Hook:** Testing OCR changes by glancing at 3 screenshots?
One swapped zero for O or eight for B can ruin an invoice ID while looking good at a glance! Measure normalized Levenshtein Character Error Rate across a golden document set so every preprocessing tweak has objective proof.

### Short 4: Stop OCRing Born-Digital PDFs—Extract Native Text Vectors!
**Hook:** Converting crisp software-generated PDFs into PNGs just to run OCR?
If an invoice was exported digitally from Stripe or Word, its exact ASCII characters already sit inside the PDF text layer! Rasterizing and running OCR introduces needless zero/O typos and slows jobs 50x. Check native PDF text first—OCR ONLY scanned pages!

### Short 5: The 2D Integral Image Trick That Speeds Thresholding Up 100x!
**Hook:** Local adaptive window loop taking 4 seconds per 4K scan?
Re-summing 31x31 neighbors per pixel does over 10 billion ops per page! Build ONE cumulative 2D Integral Image table up front, then look up ANY box average in just 4 additions (O(1) time regardless of window size)!

### Short 6: Why Recursive Connected Components Crash on High-Res Scans!
**Hook:** Getting RecursionError running flood-fill on document images?
A single connected dark scan border or thick header letter spans thousands of pixels—instantly blowing Python's 1,000-frame recursion stack! Write connected-component bounding-box segmentation using an explicit Python list stack instead.

### Short 7: Don't Feed Harsh Binary Black-and-White to Modern Vision LLMs!
**Hook:** Surprised Vision transformers score worse after hard thresholding?
Classic Tesseract loves crisp denoised binary ink, whereas modern neural transformers and Vision-LLMs learn anti-aliased subtle strokes from grayscale! Resize clean scans to ~300 DPI grayscale first and benchmark CER for your exact recognizer.

### Short 8: Always Deskew Tilted Phone Scans Before Cropping Lines!
**Hook:** 5-degree rotated mobile invoice cutting off half the total column?
Even a tiny 5-degree tilt causes horizontal row crops to slice diagonally across two different table rows! Estimate dominant angle via Hough lines or projection variance and rotate upright BEFORE running line segmentation or recognition.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`ocr_pipeline.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 9 (`rgb_to_gray`):** Defines the core reusable function for this practical lab.
- **Line 11 (`return [`):** Returns the verified result so both callers and automated tests can check it.
- **Line 17 (`global_threshold`):** Defines the core reusable function for this practical lab.
- **Line 19 (`return [[1 if px < cutoff else 0 for px in row] `):** Returns the verified result so both callers and automated tests can check it.
- **Line 22 (`adaptive_mean_threshold`):** Defines the core reusable function for this practical lab.
- **Line 24 (`h`):** Sets up the structured data or rule configuration used by the demo.
