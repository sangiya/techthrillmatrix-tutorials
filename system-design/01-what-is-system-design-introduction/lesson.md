# System Design Basics: Plan a School Reading App

## Start with a student's need

Students need a place to open their assigned reading pages. Before drawing servers, say what the user must be able to do. That is a requirement.

## Clarify who uses the app

Imagine a school with one hundred students using the reading app. Ask how often each person visits. That helps you start estimating the work the app will do.

## Make a starting estimate

Suppose each student opens about five pages every school day. Multiply one hundred by five. That gives an estimate of five hundred page requests per day.

## Draw the simplest request path

A browser asks the app for an assigned page. The app reads the corresponding data and sends the page back. Start with that path in your design.

## Ask when requests arrive

Five hundred requests spread through a day may be easy to serve. If everyone opens the app during the same class, the busiest minute can be much harder than the average.

## Plan for one failure

What if the stored reading page cannot load? Decide what the student should see, and what the team should measure to find the cause.

## Run the workload model

The practice program multiplies student count by pages per student. It returns five hundred. This number is an estimate to discuss, not a server capacity measurement.

## Change an assumption

What happens to our estimate if two hundred students use the app at the same rate? The estimate doubles to one thousand requests. You still need a separate estimate for the busiest minute.

## Practice

Double the student count, then explain why the result still cannot tell you the busiest minute.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://architecturenotes.co/>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Estimate a service's daily workload."""

def daily_page_requests(students, pages_per_student):
    return students * pages_per_student


if __name__ == "__main__":
    print(daily_page_requests(100, 5))
```

**Line-by-Line Explanation:**
- **Line 3 (`daily_page_requests`):** Defines the core reusable function for this practical lab.
- **Line 4 (`return students * pages_per_student`):** Returns the verified result so both callers and automated tests can check it.
- **Line 7 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 8:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain System Design (System Design Basics: Plan a School Reading App) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in System Design, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your System Design implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
