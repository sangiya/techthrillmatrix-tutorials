# Internet Basics: Follow One Web Address

## Start with a web address

Imagine opening the notes page at example dot com slash notes. Before your browser can open the page, it needs to know where to connect and what to request.

## Read the parts of the address

A web address can tell the browser the scheme, host name, and path. In our example, HTTPS is the scheme, example dot com is the host, and slash notes is the path.

## Find the computer

The browser needs a network address for the host name example dot com. DNS helps find an address the browser can use to connect.

## Open the connection

Once the browser has an address, it can connect and establish secure communication for HTTPS. The host identifies the destination. The path still tells the server which resource the browser wants.

## Ask for the notes page

The browser sends an HTTP request for slash notes over the connection. The server responds, for example with a successful result and the page content.

## Changing the path changes the request

Keep the same host and change slash notes to slash courses. The browser can ask the same host for a different resource.

## Try splitting a URL in Python

The practice script splits the notes address into its host and path. It prints example dot com and slash notes. The script is a local parsing example, so it does not call the server.

## Predict the missing path

What path does our practice script return if the address contains the host without a path? It uses a single slash as the default path. Add a query and check whether the path changes.

## Practice

Run the URL parser with a different path and a query string. Explain which field identifies the host.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/How_does_the_Internet_work>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Read a host from a web address."""

from urllib.parse import urlsplit


def host_and_path(address):
    parts = urlsplit(address)
    return parts.hostname, parts.path or '/'


if __name__ == "__main__":
    print(host_and_path('https://example.com/notes'))
```

**Line-by-Line Explanation:**
- **Line 6 (`host_and_path`):** Defines the core reusable function for this practical lab.
- **Line 7 (`parts`):** Sets up the structured data or rule configuration used by the demo.
- **Line 8 (`return parts.hostname, parts.path or '/'`):** Returns the verified result so both callers and automated tests can check it.
- **Line 11 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 12:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Networking (Internet Basics: Follow One Web Address) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Networking, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Networking implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
