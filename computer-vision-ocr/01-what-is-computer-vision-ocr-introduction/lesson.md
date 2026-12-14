# Lecture & Study Notes — How Computers See Images & Read Text (OCR)

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **Vision & OCR**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **Computer Vision & OCR** cleanly from zero.

## 2. Everyday Real-World Analogy: Cleaning a Blurry Paper Receipt With Flashlight & Filter
When humans look at a photo of a grocery receipt, our eyes instantly skip shadows and read the numbers. Yet to a computer, a photo is just millions of tiny colored number squares called pixels! Computer Vision teaches machines how to clean lighting, sharpen black text on white paper, and accurately convert photographed bills or IDs into searchable digital text using OCR.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **Pixels (Tiny Tiles)** | Every digital picture is a grid of light numbers |
| 2 | **Cleanup (Thresholding)** | Separate crisp dark letters cleanly from shadows |
| 3 | **OCR Reader (Text Out)** | Reads cleaned regions into real editable characters |

## 4. Jargon Buster Glossary
- **Pixels (Tiny Tiles):** Every digital picture is a grid of light numbers.
- **Cleanup (Thresholding):** Separate crisp dark letters cleanly from shadows.
- **OCR Reader (Text Out):** Reads cleaned regions into real editable characters.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Sending dark, crooked raw photos straight to text recognition.
- **Fix:** Clean contrast and alignment first before OCR reading.

## 6. Worked example and checked output

**Check the text read from a receipt.** A text reader returns lines from a receipt image. Our sample has uneven spaces and a blank line. Clean the spaces so a person can check the item and price more easily.

From this lesson folder, run python intro_lab.py. The expected output is ['Notebook 2.50', 'Pen 1.00']. Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Try a character the reader misrecognized. Explain why removing spaces cannot fix that reading error.

## 7. Quick Self-Check Quiz & Homework
- **Question:** What is every digital photo built out of for computers?
- **Answer:** A Grid of Numbered Pixels
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../computer-vision-ocr/02-image-preprocessing-threshold-ocr/README.md)!

*You have completed this module. Explore the course playlist for more practical examples and new lessons.*


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*
