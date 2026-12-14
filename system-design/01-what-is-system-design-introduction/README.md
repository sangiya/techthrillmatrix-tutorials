# System Design Chapter 1: What Is System Design? Scaling Apps To Millions

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-microservices-vs-monolith/README.md)!

## What You Will Learn
1. **Real-World Story (Growing a One-Chef Cafe Into a Citywide Food Hall):** Understand why System Design Basics matters in plain language.
2. **3 Simple Core Parts:** `Load Balancer (Host)`, `Cache (Front Counter)`, and `Replicas & Backups`.
3. **Common Beginner Mistake & Safe Fix:** `Running everything on one server with zero caching or backups` -> `Eliminate single points of failure with balancers and caches`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://architecturenotes.co/
