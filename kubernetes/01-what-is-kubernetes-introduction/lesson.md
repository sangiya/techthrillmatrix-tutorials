# Kubernetes Basics: Keep an App Running

## Why ask for three copies?

Imagine a library website needs three running copies so students can still open it when one stops. Someone must notice the missing copy and replace it. Kubernetes can help manage that work.

## What Kubernetes manages

Kubernetes runs containerized applications on machines in a cluster. You describe how the app should run. Kubernetes tries to make the cluster match that description.

## What is a Pod?

Kubernetes runs containers inside units called Pods. For this lesson, put one copy of the library app in each Pod. Three copies means three Pods.

## A Deployment describes the target

A Deployment can declare that the library app should have three replicas. A replica is another instance of the Pod. The Deployment helps keep the requested number running.

## What happens when one copy stops?

The library app needs three Pods, but only two are running right now. The controller works to restore the desired count. That means one more Pod is needed in this example.

## Why apps use a Service

A replacement Pod can get a new address. Clients should not have to discover every new address. A Kubernetes Service gives clients a stable way to reach the matching Pods.

## Try the count in Python

The practice program compares the desired number of copies with the running number. Enter three for desired and two for running. The result is one. That represents one missing copy.

## Check your understanding

If three copies are requested and three are running, how many are missing? Zero are missing. If only two remain, the controller needs to bring the system back to three.

## Practice

Run the model for three cases: one missing copy, the exact count, and one excess copy. Explain what each result means.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://kubernetes.io/docs/concepts/overview/>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Compare desired and running copies."""

def replica_difference(desired, running):
    return desired - running


if __name__ == "__main__":
    print(replica_difference(3, 2))
```

**Line-by-Line Explanation:**
- **Line 3 (`replica_difference`):** Defines the core reusable function for this practical lab.
- **Line 4 (`return desired - running`):** Returns the verified result so both callers and automated tests can check it.
- **Line 7 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 8:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Kubernetes (Kubernetes Basics: Keep an App Running) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Kubernetes, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Kubernetes implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
