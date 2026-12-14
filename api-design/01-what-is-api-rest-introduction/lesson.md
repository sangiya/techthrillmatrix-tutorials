# Lecture & Study Notes — What Is an API? How Software Apps Talk

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **API Design**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **APIs and REST** cleanly from zero.

## 2. Everyday Real-World Analogy: Restaurant Waiter Between Customer Table & Kitchen
When you sit at a restaurant, you never walk straight into the hot kitchen to cook food or touch the stove yourself! Instead, a polite Waiter brings you a clear Menu, carries your written order safely into the kitchen, and delivers your meal cleanly back to your table. An API is that digital waiter connecting your phone screen to cloud servers safely.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **Request (Your Order)** | Clear GET, POST or DELETE action sent cleanly |
| 2 | **API Waiter (Contract)** | Checks permissions, formats & kitchen safety rules |
| 3 | **Response Status (200/404)** | Clear code saying Success or Not Found cleanly |

## 4. Jargon Buster Glossary
- **Request (Your Order):** Clear GET, POST or DELETE action sent cleanly.
- **API Waiter (Contract):** Checks permissions, formats & kitchen safety rules.
- **Response Status (200/404):** Clear code saying Success or Not Found cleanly.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Returning vague errors or allowing duplicate charges on retry.
- **Fix:** Use clear HTTP codes and idempotency keys safely.

## 6. Worked example and checked output

**Look up an order.** A shop keeps one practice order with the number seven. A request for that order returns a success status and its details. An unknown number returns a clear missing order response.

From this lesson folder, run python intro_lab.py. The expected output is (200, {'item': 'notebook', 'state': 'ready'}). Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Add a second order and test both lookup outcomes. The function models request handling locally.

## 7. Quick Self-Check Quiz & Homework
- **Question:** Which HTTP status code cleanly confirms order found?
- **Answer:** 200 OK
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../api-design/02-rest-idempotency-rate-limiting/README.md)!

*You have completed this module. Explore the course playlist for more practical examples and new lessons.*


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*
