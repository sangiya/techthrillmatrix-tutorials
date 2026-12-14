# Testing & QA Chapter 1: What Is Software Testing & QA? Catch Bugs First

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-property-testing-contract-fuzzing/README.md)!

## What You Will Learn
1. **Real-World Story (Pilot Pre-Flight Checklist Before Every Airplane Takeoff):** Understand why Software Testing & QA matters in plain language.
2. **3 Simple Core Parts:** `Arrange (Setup State)`, `Act (Run Function)`, and `Assert (Verify Result)`.
3. **Common Beginner Mistake & Safe Fix:** `Relying only on slow manual clicking after every change` -> `Write fast automated unit tests guarding core math & logic`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://docs.python.org/3/library/unittest.html
