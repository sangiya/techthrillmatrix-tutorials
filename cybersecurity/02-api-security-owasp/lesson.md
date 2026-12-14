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
