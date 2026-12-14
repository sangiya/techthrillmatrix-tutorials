# Lecture & Study Notes — What Is Frontend & React? Building Web Screens

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **Frontend React**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **Frontend Web & React** cleanly from zero.

## 2. Everyday Real-World Analogy: LEGO Building Blocks With Live Digital Noticeboards
Whenever you tap a shopping cart, play video, or type in a search bar, everything visible on your screen is the Frontend! Instead of rewriting a whole webpage manually whenever one cart number changes, React breaks screens into reusable LEGO blocks called Components — automatically updating ONLY the tiny changing cart badge smoothly without blinking.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **HTML/CSS Look** | Text buttons, colors and readable mobile layouts |
| 2 | **React Components** | Reusable header, card and button LEGO pieces |
| 3 | **State (Live Memory)** | Remembers cart counts and refreshes smoothly |

## 4. Jargon Buster Glossary
- **HTML/CSS Look:** Text buttons, colors and readable mobile layouts.
- **React Components:** Reusable header, card and button LEGO pieces.
- **State (Live Memory):** Remembers cart counts and refreshes smoothly.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Letting fast repeated clicks overwrite newer data out of order.
- **Fix:** Use clean state updates and cancel stale network requests.

## 6. Worked example and checked output

**Update the state of a shopping list.** A shopping list has two items. When a shopper checks off bread, only bread changes in the next view. Keep the original list so you can compare what changed.

From this lesson folder, run python intro_lab.py. The expected output is {'bread': True, 'milk': False}. Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Add a third item and predict the next state. This function models state updates before building a React component.

## 7. Quick Self-Check Quiz & Homework
- **Question:** What React piece lets you reuse a Button card everywhere?
- **Answer:** A Component
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../frontend-react/02-state-rendering-race-conditions/README.md)!

*You have completed this module. Explore the course playlist for more practical examples and new lessons.*


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*
