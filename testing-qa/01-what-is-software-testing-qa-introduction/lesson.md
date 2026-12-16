# Testing Basics: Check a Ticket Price Rule

## Start with a ticket rule

A museum charges five dollars for children aged twelve and under, and ten dollars for older visitors. A software test checks that the app follows that rule for a chosen input.

## Make the expected result clear

Give the function the age of a nine-year-old visitor. The rule predicts five dollars. A test compares that expected value with the result from the program.

## Test both sides of the boundary

Twelve is the last age that receives the lower price. Thirteen is the first age that pays ten dollars. Check both values to catch a mistake at the boundary.

## Why a boundary can fail

Imagine the program only gives the lower price to ages below twelve. A nine-year-old test still passes, but the test for age twelve catches the problem.

## Keep invalid inputs separate

A negative age is outside the ticket rule. A useful test expects a clear error for that invalid input.

## Read a failed test

A failed test can show the input, the expected value, and what the code returned. Use those three pieces to work out which part of the rule the program violated.

## Run the local tests

Our practice tests check the adjacent ages twelve and thirteen. The test for twelve expects five dollars. The test for thirteen expects ten.

## Choose the next test

Which test would you add to see whether invalid ages are rejected? Try negative one and expect an error. Then explain how this check differs from the boundary tests.

## Practice

Add a test for age negative one that expects ValueError. Explain why that check differs from testing ages twelve and thirteen.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://docs.python.org/3/library/unittest.html>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Test the edge of a ticket rule."""

def ticket_price(age):
    if age < 0:
        raise ValueError('Age must be nonnegative')
    return 5 if age <= 12 else 10


if __name__ == "__main__":
    print(ticket_price(12))
```

**Line-by-Line Explanation:**
- **Line 3 (`ticket_price`):** Defines the core reusable function for this practical lab.
- **Line 4 (`if age < 0:`):** Applies the safety guardrail or business rule check before continuing.
- **Line 5 (`raise ValueError('Age must be nonnegative')`):** Fails fast with a clear error when invalid or unsafe input is passed.
- **Line 6 (`return 5 if age <= 12 else 10`):** Returns the verified result so both callers and automated tests can check it.
- **Line 9 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 10:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Testing & QA (Testing Basics: Check a Ticket Price Rule) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Testing & QA, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Testing & QA implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
