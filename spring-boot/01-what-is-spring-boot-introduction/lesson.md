# Spring Boot Basics: Follow One Book Order

## Start with a book order

A bookshop gets a request for two books at five dollars each. The app checks the request and calculates ten dollars. Those two responsibilities can live in separate places.

## How Spring Boot helps

Spring Boot helps you start a Java application with common Spring configuration in place. In a web app, you can focus on what happens when a request arrives and what reply the app sends.

## The request reaches a controller

The customer sends an order request with a quantity. A controller receives that request and delegates the price calculation to a service.

## The service handles the business rule

The order service knows that one book costs five dollars. It multiplies the price by the quantity and returns ten dollars to the caller.

## Handle a quantity of zero

A customer submits an order for zero books. That request does not meet the shop's rule. Our example returns status 400 and tells the customer to choose at least one book.

## A useful separation

Suppose the shop changes the price from five dollars to six. The service calculation changes. The request still arrives with the same quantity field.

## Try the practice model

The practice lab uses a Python function to model the handler and the service. Run it for two books and check the result. The Spring Boot chapter that follows builds the Java version.

## Explain it back

Which piece should contain the book price rule: the request handler or the service? Put it in the service. The handler receives the request and turns the result into a response.

## Practice

Change the price only in the practice service, then compare the valid order result with the quantity-zero result.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://spring.io/guides/gs/spring-boot>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Separate the request handler from the order rule."""

def order_total(quantity):
    return quantity * 5


def handle_order(quantity):
    if quantity < 1:
        return 400, 'Choose at least one book'
    return 200, order_total(quantity)


if __name__ == "__main__":
    print(handle_order(2))
```

**Line-by-Line Explanation:**
- **Line 3 (`order_total`):** Defines the core reusable function for this practical lab.
- **Line 4 (`return quantity * 5`):** Returns the verified result so both callers and automated tests can check it.
- **Line 7 (`handle_order`):** Defines the core reusable function for this practical lab.
- **Line 8 (`if quantity < 1:`):** Applies the safety guardrail or business rule check before continuing.
- **Line 9 (`return 400, 'Choose at least one book'`):** Returns the verified result so both callers and automated tests can check it.
- **Line 10 (`return 200, order_total(quantity)`):** Returns the verified result so both callers and automated tests can check it.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Spring Boot (Spring Boot Basics: Follow One Book Order) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Spring Boot, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Spring Boot implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
