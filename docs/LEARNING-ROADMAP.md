# TechThrillMatrix Learning Roadmap (V4 Continuous Academy)

**Channel:** https://www.youtube.com/@TechThrillMatrix

## Continuous Course Architecture (Levels 0–9)
Courses are maintained continuously and ordered cleanly by prerequisite sequence—new features, security advisories, framework versions, and exercises are added incrementally without closing tracks permanently:
- **Level 0–2 (Accessible Foundations)**: Everyday analogies, hardware/digital basics, setup, terminology, first runnable example.
- **Level 3–4 (Implementation & Internals)**: Complete core features, patterns, visual execution flows, debugging, common mistakes.
- **Level 5–6 (Production, Security & Trade-offs)**: Testing, DevSecOps, monitoring, performance, architecture selection (when to use vs avoid).
- **Level 7–9 (Projects, Interviews & Releases)**: Synthetic enterprise case studies, worked exercises, role-specific interview Q&A, version migrations.

---

## Path 1–5 Authored A-to-Z Sequence (28 Current Lesson Packages)

### Path 1: Coding & Systems Foundations (Students, Beginners & General Learners)
1. [java/01-hello-java](../java/01-hello-java/README.md) — JDK vs JVM, `javap -c` bytecode inspection, CLI arguments, Java vs Python/Go tradeoffs.
2. [git/01-rebase-vs-merge-conflict-recovery](../git/01-rebase-vs-merge-conflict-recovery/README.md) — Merge vs Rebase linear history, `--force-with-lease`, `cherry-pick`, and `git reflog` commit rescue.
3. [linux-shell/01-processes-signals-pipes-debugging](../linux-shell/01-processes-signals-pipes-debugging/README.md) — Processes, signals, exit codes, and stream debugging.
4. [python/01-async-asyncio-concurrency](../python/01-async-asyncio-concurrency/README.md) — AsyncIO event loops, `asyncio.gather()`, `Semaphore` rate bounds, vs Threading/Multiprocessing.
5. [sql/01-indexes-explain-query-plan](../sql/01-indexes-explain-query-plan/README.md) — B-Tree indexes, `EXPLAIN QUERY PLAN` (`SCAN` -> `SEARCH`), and sargable queries.

### Path 2: Modern Java, Python & Full-Stack Engineering
6. [java/02-records-streams-optionals](../java/02-records-streams-optionals/README.md) — Immutable Java Records, Streams, and safe Optionals.
7. [java/03-virtual-threads-structured-concurrency](../java/03-virtual-threads-structured-concurrency/README.md) — Scaling concurrent I/O with Java 21+ Virtual Threads.
8. [spring-boot/01-di-transactions-rest-architecture](../spring-boot/01-di-transactions-rest-architecture/README.md) — DI containers, transaction proxy boundaries, and structured REST errors.
9. [python/02-pydantic-type-safe-apis](../python/02-pydantic-type-safe-apis/README.md) — Strict schema validation at API edges.
10. [frontend-react/01-state-rendering-race-conditions](../frontend-react/01-state-rendering-race-conditions/README.md) — Stale closures, `AbortController`, and UI render consistency.
11. [sql/02-transactions-mvcc-deadlocks](../sql/02-transactions-mvcc-deadlocks/README.md) — ACID isolation levels, MVCC snapshots, and deadlock prevention.
12. [testing-qa/01-property-testing-contract-fuzzing](../testing-qa/01-property-testing-contract-fuzzing/README.md) — Shrinking edge-case bugs & API contracts automatically.

### Path 3: AI Agents, RAG, MCP Automation & Computer Vision
13. [ai-agents/01-first-ai-agent-python](../ai-agents/01-first-ai-agent-python/README.md) — Observe-Think-Act tool loop, safe operator allow-lists, and `max_steps` guards.
14. [automation/01-mcp-servers-explained](../automation/01-mcp-servers-explained/README.md) — JSON-RPC 2.0 MCP server (`initialize`, `tools/list`, `tools/call`) with unit tests.
15. [ai-agents/02-rag-vector-search-python](../ai-agents/02-rag-vector-search-python/README.md) — Chunking, hybrid BM25 + vector ranking, and grounded citations.
16. [computer-vision-ocr/01-image-preprocessing-threshold-ocr](../computer-vision-ocr/01-image-preprocessing-threshold-ocr/README.md) — Adaptive thresholding and document OCR pipelines.

### Path 4: Cloud, Docker, Kubernetes, CI/CD & Cybersecurity
17. [docker/01-multi-stage-dockerfiles](../docker/01-multi-stage-dockerfiles/README.md) — Multi-stage image minimization, layer caching, and non-root containers.
18. [kubernetes/01-pods-deployments-probes](../kubernetes/01-pods-deployments-probes/README.md) — Deployments, Readiness/Liveness probes, and zero-downtime rollouts.
19. [devops-cicd/01-github-actions-pipelines-supply-chain](../devops-cicd/01-github-actions-pipelines-supply-chain/README.md) — Parallel CI waves, pinned action SHAs, and supply-chain checks.
20. [cloud-aws/01-s3-iam-least-privilege-presigned](../cloud-aws/01-s3-iam-least-privilege-presigned/README.md) — Least-privilege IAM boundaries and presigned direct uploads.
21. [cybersecurity/01-api-security-owasp](../cybersecurity/01-api-security-owasp/README.md) — OWASP API1 (BOLA/IDOR) exploit vs object-level authorization defense.
22. [cybersecurity/02-jwt-oauth2-pkce-security](../cybersecurity/02-jwt-oauth2-pkce-security/README.md) — Stopping `alg=none` JWT attacks and securing OAuth2 PKCE.

### Path 5: Distributed System Design, Kafka, Networking & SRE
23. [networking-protocols/01-tls-dns-http2-grpc-deep-dive](../networking-protocols/01-tls-dns-http2-grpc-deep-dive/README.md) — DNS resolution, TLS 1.3 handshakes, HTTP/2 multiplexing, and gRPC frames.
24. [api-design/01-rest-idempotency-rate-limiting](../api-design/01-rest-idempotency-rate-limiting/README.md) — Idempotency-Keys & Token Bucket 429 rate limiters.
25. [system-design/01-microservices-vs-monolith](../system-design/01-microservices-vs-monolith/README.md) — Modular Monolith vs Microservices tradeoffs & Circuit Breaker simulation.
26. [system-design/02-redis-caching-stampede-patterns](../system-design/02-redis-caching-stampede-patterns/README.md) — Cache-aside, singleflight locks, and stampede mitigation.
27. [kafka-streaming/01-event-driven-kafka-dlq-idempotency](../kafka-streaming/01-event-driven-kafka-dlq-idempotency/README.md) — Partitioned consumer groups, idempotency, and Dead-Letter Queues.
28. [observability/01-opentelemetry-traces-logs-metrics](../observability/01-opentelemetry-traces-logs-metrics/README.md) — Distributed traces, structured logs, percentiles, and tail sampling.

---

## Upcoming Expanded Catalogs (Candidate Backlog — Tracked in Studio Coverage Matrix)
Expansion candidates are deduplicated across **16 curriculum registries** covering Digital Literacy & Hardware, CS/Math, OS & Compilers, 20+ Programming Languages, DSA, Frontend/Backend/Mobile, SQL/NoSQL, AI/Vision/Biometrics, Data/BI, Cloud/DevOps/K8s, **21-Module VAPT & Security Academy**, **CI/CD & Language-by-Language QA/Playwright Automation**, Telecom (USSD/IVR/SMPP/SIP/5G), ERP/SAP, UI/UX, Career Paths, and Synthetic Enterprise Projects. Explore the course playlist for updates as new validated lessons are released.
