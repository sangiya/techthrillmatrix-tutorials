# Python Basics: Calculate a Shopping Total

## Start with a shopping question

A shop sells notebooks at four dollars each. Maya buys three. We want Python to calculate twelve dollars and show the result.

## What Python does

Python is a language for giving instructions to a computer. When you run the file, Python follows the instructions and can print the shopping total.

## Use names for values

In our example, price is a name for four and quantity is a name for three. Names let us use the same calculation again when the values are different.

## Multiply the inputs

A total price is the price per notebook multiplied by the number of notebooks. Four times three gives twelve. In Python, an asterisk represents multiplication.

## Make the calculation reusable

A function groups instructions under a name. Our function is called total cost. Give it the price and quantity. It returns the result so another part of the program can use it.

## Handle input that makes no sense

A negative quantity is invalid for this shopping example. The lab function checks its inputs and reports an error instead of calculating a negative price.

## Run the example

Run the practice program with four dollars and a quantity of three. The program prints twelve. Run the tests to verify the result and the negative quantity check.

## Predict a change

What happens if Maya decides to buy zero notebooks? Four times zero is zero. Try one other quantity, and predict the answer before running the program.

## Practice

Try valid quantities zero, one, and three, then compare how the function reacts to a negative quantity.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://docs.python.org/3/tutorial/>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Calculate a shopping total."""

def total_cost(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('Use nonnegative values')
    return price * quantity


if __name__ == "__main__":
    print(total_cost(4, 3))
```

**Line-by-Line Explanation:**
- **Line 3 (`total_cost`):** Defines the core reusable function for this practical lab.
- **Line 4 (`if price < 0 or quantity < 0:`):** Applies the safety guardrail or business rule check before continuing.
- **Line 5 (`raise ValueError('Use nonnegative values')`):** Fails fast with a clear error when invalid or unsafe input is passed.
- **Line 6 (`return price * quantity`):** Returns the verified result so both callers and automated tests can check it.
- **Line 9 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 10:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Python (Python Basics: Calculate a Shopping Total) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Python, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Python implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
