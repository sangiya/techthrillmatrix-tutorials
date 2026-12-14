# API Design Chapter 1: What Is an API? How Software Apps Talk

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-rest-idempotency-rate-limiting/README.md)!

## What You Will Learn
1. **Real-World Story (Restaurant Waiter Between Customer Table & Kitchen):** Understand why APIs and REST matters in plain language.
2. **3 Simple Core Parts:** `Request (Your Order)`, `API Waiter (Contract)`, and `Response Status (200/404)`.
3. **Common Beginner Mistake & Safe Fix:** `Returning vague errors or allowing duplicate charges on retry` -> `Use clear HTTP codes and idempotency keys safely`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview
