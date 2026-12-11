# Docker Lesson 1: What Is Docker? (Beginner & Non-IT Friendly Introduction)

Welcome! This first lesson explains Docker from zero experience using simple real-world examples—before jumping into advanced Dockerfile optimization in [Lesson 2](../02-multi-stage-dockerfiles).

## What You Will Learn
1. **The "Works on My Laptop" Problem** — Why apps behave differently on another computer.
2. **The Shipping Container Analogy** — How standard boxes solved cargo transport—and now solve software transport.
3. **The 3 Core Parts of Docker** — `Dockerfile` (Recipe), `Image` (Sealed Box), and `Container` (Running App).
4. **Containers vs Virtual Machines** — House vs Lunchbox (seconds vs minutes).
5. **Your First Tested Example** — Run our 4-line `Dockerfile` check below!

## Verify Locally
```bash
python -m unittest test_docker_intro_helper.py -v
```

## Official References
- https://docs.docker.com/get-started/docker-overview/
- https://docs.docker.com/get-started/workshop/02_our_app/
