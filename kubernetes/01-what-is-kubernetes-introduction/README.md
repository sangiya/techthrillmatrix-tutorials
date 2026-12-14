# Kubernetes Chapter 1: What Is Kubernetes? Managing Many Containers

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-pods-deployments-probes/README.md)!

## What You Will Learn
1. **Real-World Story (Air Traffic Controller & Harbor Master):** Understand why Kubernetes Containers matters in plain language.
2. **3 Simple Core Parts:** `Pod (Tiny Boat)`, `Deployment (Captain)`, and `Service (Harbor Dock)`.
3. **Common Beginner Mistake & Safe Fix:** `Running only 1 Pod so any crash breaks the site` -> `Run 2+ replicas with health probes cleanly`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://kubernetes.io/docs/concepts/overview/
