# System Design 01: Microservices vs Modular Monolith & Circuit Breakers Explained

> **Channel:** https://www.youtube.com/@TechThrillMatrix  
> **Track:** Software Architecture & Distributed Systems  
> **Design Family:** `architect-blueprint`

## 1. Learning Objectives
1. Compare **Monolith**, **Modular Monolith**, and **Microservices** honestly without hype.
2. Understand how a single slow downstream dependency causes **cascading thread-pool exhaustion**.
3. Implement and test a **Circuit Breaker (`CLOSED -> OPEN -> HALF_OPEN`)** in Python (`resilient_service_sim.py`).

## 2. Architecture Decision Matrix
| Architecture | Best When | Avoid When | Operational Cost |
|---|---|---|---|
| **Modular Monolith** | 1–25 engineers, evolving domain, strict ACID transactions | Independent language/GPU scaling per module | Low (single deploy, simple tracing) |
| **Microservices** | Independent scaling, autonomous large teams, fault isolation | Small startup MVP (adds network latency & distributed bugs) | High (service mesh, distributed tracing, CI/CD) |

## 3. Runnable Simulation & Verified Output
```sh
python resilient_service_sim.py
python -m unittest test_resilience.py -v
```
Actual output:
```text
tick=0 healthy=False outcome=UPSTREAM_ERROR state=CLOSED
tick=1 healthy=False outcome=UPSTREAM_ERROR state=OPEN
tick=2 healthy=False outcome=FALLBACK_FAST_FAIL state=OPEN
tick=3 healthy=False outcome=UPSTREAM_ERROR state=OPEN
tick=4 healthy=True outcome=FALLBACK_FAST_FAIL state=OPEN
tick=5 healthy=True outcome=OK state=CLOSED
```
Tests: `test_state_transitions_closed_open_half_open_closed` — **1 passed (OK)**.
