# Computer Vision OCR Preprocessing: Adaptive Thresholding & CER

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #14:** Computer vision and biometrics | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`ai-agents/02-rag-vector-search-python`](../../ai-agents/02-rag-vector-search-python/README.md)

## Learning Objectives
- Luminance Grayscale, Local Window Binarization, Segmentation & Levenshtein CER

## Everyday Intuition (Level 0-2 Beginner Entry)
Throw an un-preprocessed smartphone photo of a shadowed invoice or receipt directly into an OCR engine and Character Error Rate skyrockets—dropping digits or turning whole shaded corners into solid black blobs! Why do global brightness cutoffs fail so badly under uneven desk lighting? Today inside ocr_pipeline.py, we implement Rec.601 luminance grayscale, adaptive local-window binarization, connected-component character segmentation, and Levenshtein Character Error Rate scoring cleanly in zero-dependency Python.

## Internal Architecture & Flow (Level 3-4)
- **1. Rec.601 RGB -> Luma**: 0.299 R + 0.587 G + 0.114 B matches human contrast perception
- **2. Adaptive Thresholding**: Compares each pixel against local neighborhood mean - C
- **3. Connected Components**: Isolates clean glyph bounding boxes left-to-right
- **4. Levenshtein CER Gate**: Benchmarks pipeline accuracy objectively across golden docs
- **Find Unvisited Ink (1)**: Starts new glyph bounding box
- **Iterative Stack DFS**: Avoids Python RecursionError on 300-DPI blobs
- **Left-to-Right Sort**: Orders boxes cleanly for recognizer sequence
- **300 DPI / ~30px Cap Height**: Prevents missing commas, decimals & small-font subscripts
- **Perspective Deskew First**: Straightens rotated mobile shots BEFORE line crop
- **Gentle Denoise (Median)**: Removes salt-and-pepper noise while keeping sharp glyph edges
- **Naive Window O(W*H*r^2)**: Sluggish 12B ops on 300-DPI pages
- **Integral Table O(W*H)**: Constant 4-corner lookup for ANY radius
- **1. Horizontal Row Projections**: Detects whitespace valleys slicing clean horizontal text lines
- **2. Vertical Column Gaps**: Keeps Qty, Item, and Price strictly paired per row
- **3. Bounded Line Recognition**: Prevents cross-column merged garbage tokens
- **Clean + Shadow + Skew Slices**: Avoid overfitting thresholds to easy flatbed docs
- **Track CER + Field Exact Match**: Ship updates only when worst-slice accuracy improves

## When to Use vs. When to Avoid (Trade-off Matrix)
| Document Type | Best First Step | Avoid |
| --- | --- | --- |
| Born-Digital PDF | Native PDF text layer parse | Unnecessary rasterize + slow OCR errors |
| Flat White Scanner | Rec.601 Gray + Otsu cutoff | Blind fixed 128 on dark ink scans |
| Shadowed Phone Shot | Deskew + Adaptive / Sauvola | Global cutoff destroying half the page |

## Runnable Source Files & Verification Command
- **Source & Tests:** `ocr_pipeline.py`, `test_ocr_pipeline.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python ocr_pipeline.py
global_boxes_under_shadow: [(4, 0, 7, 3)]
adaptive_boxes_under_shadow: [(1, 1, 1, 2), (4, 0, 6, 3)]
cer_raw: 0.25
cer_preprocessed: 0.0
```

## Common Mistakes & Production Fix
### Global Threshold vs Local Adaptive Window
**Problematic Pattern:**
```text
# Bright ink 120 erased; shaded paper 90 turns solid black!
```
**Production-Safe Pattern:**
```text
is_ink = px < (local_window_mean - c_offset) # Separates both!
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `ocr_pipeline.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_ocr_pipeline.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Computer Vision OCR Preprocessing: Adaptive Thresholding & CER fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Computer Vision OCR Preprocessing: Adaptive Thresholding & CER.

## Course Navigation
- **Prerequisites:** [`ai-agents/02-rag-vector-search-python`](../../ai-agents/02-rag-vector-search-python/README.md)
- **Next Lesson:** [`docker/01-multi-stage-dockerfiles`](../../docker/01-multi-stage-dockerfiles/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html
- https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
