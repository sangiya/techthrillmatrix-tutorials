# API Security: Give Users Access Only to Their Own Orders

## What we will learn

A shop account lets a customer sign in and read their own orders. Today we will separate signing in from checking an order, follow an ownership rule and test that rule.

## Identity and permission

Authentication answers who made the request. Authorization answers whether that person can read this particular order. Both checks must pass before showing order details.

## Check the order

Look up the requested order inside the service. Compare the order owner with the signed-in user's identity. Send order details only after the ownership check passes.

## Use one shared rule

Apply the ownership rule in a shared function so routes use the same decision. Keep the policy beside data access and log only the outcome needed for review.

## Verify expected outcomes

The local tests check two outcomes. A request without identity is rejected. An owner can read their own order and the service denies access to a different customer's order.

## Review and practice

Add a new resource such as a delivery receipt. Define who can view it, and write checks for the person allowed to view it and for a user without that permission.

## Practice

Run the tests and explain which check identifies a person and which check protects a specific order.

Run python -m unittest discover -v from this folder.

## Official References

- <https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/>

## Source Code Walkthrough (`vulnerable_vs_secure_api.py`)
```python
"""Authorized local API security lab comparing vulnerable BOLA/IDOR vs secured endpoints."""
from __future__ import annotations

from fastapi import Depends, FastAPI, Header, HTTPException, status


SYNTHETIC_ORDERS = {
    101: {"order_id": 101, "owner": "alice", "item": "Cloud Sandbox Credits", "amount_usd": 49},
    102: {"order_id": 102, "owner": "bob", "item": "Kubernetes Lab Pass", "amount_usd": 79},
}

SYNTHETIC_TOKENS = {
    "token-alice-demo": "alice",
    "token-bob-demo": "bob",
}


def get_current_user(x_demo_token: str | None = Header(default=None)) -> str:
    if not x_demo_token or x_demo_token not in SYNTHETIC_TOKENS:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing or invalid token")
    return SYNTHETIC_TOKENS[x_demo_token]


def get_order_secure_handler(order_id: int, current_user: str) -> dict:
    """SECURE: enforces object-level ownership check before returning order data."""
    order = SYNTHETIC_ORDERS.get(order_id)
    if not order or order["owner"] != current_user:
        raise HTTPException(status_code=403, detail="Forbidden: not authorized for this resource")
    return order


def create_app() -> FastAPI:
    app = FastAPI(title="TechThrillMatrix API Security Lab")

    @app.get("/secure/orders/{order_id}")
    def get_order_secure(order_id: int, current_user: str = Depends(get_current_user)):
        return get_order_secure_handler(order_id, current_user)

    return app


if __name__ == "__main__":
    user = get_current_user("token-alice-demo")
    print("Authorized order owner:", get_order_secure_handler(101, user)["owner"])
```

**Line-by-Line Explanation:**
- **Line 7 (`SYNTHETIC_ORDERS`):** Sets up the structured data or rule configuration used by the demo.
- **Line 12 (`SYNTHETIC_TOKENS`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`get_current_user`):** Defines the core reusable function for this practical lab.
- **Line 19 (`if not x_demo_token or x_demo_token not in SYNTH`):** Applies the safety guardrail or business rule check before continuing.
- **Line 20 (`raise HTTPException(status_code=status.HTTP_401_`):** Fails fast with a clear error when invalid or unsafe input is passed.
- **Line 21 (`return SYNTHETIC_TOKENS[x_demo_token]`):** Returns the verified result so both callers and automated tests can check it.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Cybersecurity & OWASP (API Security: Give Users Access Only to Their Own Orders) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Cybersecurity & OWASP, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Cybersecurity & OWASP implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
