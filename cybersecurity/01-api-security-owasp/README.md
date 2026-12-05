# Cybersecurity 01: How Hackers Exploit APIs (BOLA / IDOR) and How to Secure Them

> **Channel:** https://www.youtube.com/@TechThrillMatrix  
> **Track:** Defensive Cybersecurity & OWASP API Security  
> **Design Family:** `cyber-shield`  
> **Safety Notice:** 100% authorized local lab using synthetic in-memory data (`alice`, `bob`, dummy tokens). Never test exploits on unauthorized targets.

## 1. Learning Objectives
1. Understand **OWASP API1:2023 — Broken Object Level Authorization (BOLA / IDOR)**, the #1 API vulnerability in real-world breaches.
2. Reproduce the flaw safely on a local FastAPI endpoint where authentication exists (`401`), but ownership enforcement is missing.
3. Implement object-level authorization (`order["owner"] != current_user -> 403`) and verify both exploit and defense with automated security unit tests.

## 2. Authentication vs Authorization (The Core Mistake)
Many developers assume "I added JWT/token login, so my API is secure." **Authentication** only answers *who are you?* (`alice`). **Authorization** answers *are you allowed to read order `102`?* Without checking `order["owner"] == current_user`, any logged-in user can enumerate `/orders/101`, `/orders/102`, `/orders/103` and dump every customer's records.

## 3. Technology & Control Selection Matrix
| Defense Control | Purpose | Best When | Limitation |
|---|---|---|---|
| **Object Ownership Check (ABAC/RBAC)** | Verify `resource.owner == current_user` | Every user-owned endpoint | Must be enforced in every handler/query |
| **UUIDv4 / Non-sequential IDs** | Stop easy 101, 102, 103 guessing | Publicly exposed resource URLs | **Not a substitute** for authorization checks! |
| **API Gateway Rate Limiting** | Slow down automated enumeration | Public APIs | Doesn't stop single targeted IDOR |

## 4. Runnable Code & Verified Output
```sh
python vulnerable_vs_secure_api.py
python -m unittest test_api_security.py -v
```
Actual captured output:
```text
Authenticated user: alice
Vulnerable /vulnerable/orders/102 returned: {'order_id': 102, 'owner': 'bob', 'item': 'Kubernetes Lab Pass', 'amount_usd': 79}
Secure /secure/orders/102 blocked with HTTP 403: Forbidden: not authorized for this resource
Secure /secure/orders/101 returned: {'order_id': 101, 'owner': 'alice', 'item': 'Cloud Sandbox Credits', 'amount_usd': 49}
```
Tests: `test_unauthenticated_request_rejected`, `test_bola_exploit_works_on_vulnerable_endpoint`, `test_secure_endpoint_blocks_cross_user_access` — **3 passed (OK)**.

## 5. Exercises & Interview Questions
- **Exercise:** Add an `admin` role exception or a `/secure/orders` list endpoint that filters `SYNTHETIC_ORDERS` strictly to `current_user`, and add a regression test.
- **Interview Q:** *Does switching numeric IDs (`/orders/102`) to UUIDs fix IDOR/BOLA?* **No.** UUIDs hide predictability (security by obscurity), but if a UUID leaks in logs or emails, a missing ownership check still exposes the record.
