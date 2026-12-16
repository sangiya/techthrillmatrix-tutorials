# Observability Basics: Follow One Request

## Why did a report come back late?

Two students ask for a report at nearly the same time. One waits longer. To understand the delay, we need evidence about what happened inside the application.

## What a log tells you

A log records a detail about something that happened. A single log can tell you a job started, but it may not tell you which other messages belong to that job.

## Put a request ID in each message

Give the first report request an ID. Use the same ID whenever the app logs work for that request. Now the reader can group start and finish messages for that one request.

## Filter out the other request

The second student's report uses a different ID, even if both reports run at the same time. Filter on the first ID. The second student's messages stay outside the result.

## What a metric adds

A metric can show how many reports took too long over a period of time. Use the metric to spot a pattern and the request logs to examine one example.

## What a trace adds

A trace follows one request through the pieces of a system. It can help show whether the delay happened during report generation or while reading data.

## Try the local log exercise

The practice program filters sample messages by request ID. It returns start and finish for the first request, leaving messages for the other request out.

## Check a blank result

What should the filter return if the requested ID does not appear in the log? The result is an empty list. That tells us this sample contains no matching evidence.

## Practice

Add a timeout message with the second request's ID. Show that only the second request's result contains it.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://opentelemetry.io/docs/concepts/signals/>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Follow a request using its ID."""

def trace_messages(entries, request_id):
    return [message for key, message in entries if key == request_id]


if __name__ == "__main__":
    print(trace_messages([('r1', 'start'), ('r2', 'start'), ('r1', 'finish')], 'r1'))
```

**Line-by-Line Explanation:**
- **Line 3 (`trace_messages`):** Defines the core reusable function for this practical lab.
- **Line 4 (`return [message for key, message in entries if k`):** Returns the verified result so both callers and automated tests can check it.
- **Line 7 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 8:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Observability (Observability Basics: Follow One Request) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Observability, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Observability implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
