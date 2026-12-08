# TechThrillMatrix Tutorials (V9 Academy)

Official public learning repository for **https://www.youtube.com/@TechThrillMatrix**, structured under the **TechThrillMatrix V9 Complete Technology Academy & Visual Production Blueprint** (**50 Dedicated Learning Categories**, **4 Visible Learning Layers**, **8 Audience Profiles**, **Thrilly Visual System**, and **Levels 0–9**).

Every lesson package provides beginner-to-expert intuition (**Big picture -> How it works -> Hands-on -> Pro notes -> Quiz & recap**), glossary terms, interactive quiz questions, architecture walkthroughs, tested runnable source code (`.java` / `.py`) with automated test suites, real observed verification snapshots, exercises with worked solutions, interview Q&A, navigation links, and official references. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [docs/LEARNING-ROADMAP.md](./docs/LEARNING-ROADMAP.md).

> **Honest Production Status:** **28 authored lesson packages across 21 tracks** currently include verified runnable code, automated test evidence, `lesson.md` narration scripts, V9 four-layer storyboard metadata (`theme`, `voice`, `music`, `learning_outcomes`, `layers`, `glossary`, `quiz`, `practice`, `publish`), `academy_category_id` mappings, zero evergreen year stamps/filler tags, and `22+` clean high-intent search tags. Storyboards and course catalogs track expansion transparently without claiming unrendered videos are complete.

## Authored Lessons Inventory (28 Verified Packages · Mapped to V9 50-Category Taxonomy)
| Track | V9 Category | Lesson Package | Verified Lab |
|---|---|---|---|
| **Java** | #4 Programming languages | [01 — How Java Compiles & Runs](./java/01-hello-java/README.md) | `Main.java`, `MainTest.java` |
| **Java** | #4 Programming languages | [02 — Java Records, Streams & Optionals](./java/02-records-streams-optionals/README.md) | `ModernJavaLab.java`, `ModernJavaTest.java` |
| **Java** | #4 Programming languages | [03 — Virtual Threads & Concurrency](./java/03-virtual-threads-structured-concurrency/README.md) | `VirtualThreadBenchmark.java`, `VirtualThreadTest.java` |
| **Spring Boot** | #7 Backend & full stack | [01 — DI, Transactions & REST](./spring-boot/01-di-transactions-rest-architecture/README.md) | Runnable Simulation + Tests |
| **Python** | #4 Programming languages | [01 — AsyncIO Event Loops](./python/01-async-asyncio-concurrency/README.md) | `async_benchmark.py`, `test_async_benchmark.py` |
| **Python** | #4 Programming languages | [02 — Type-Safe API Contracts](./python/02-pydantic-type-safe-apis/README.md) | Runnable Python + Tests |
| **Frontend React** | #6 Frontend & accessibility | [01 — State & Race Conditions](./frontend-react/01-state-rendering-race-conditions/README.md) | Runnable Simulation + Tests |
| **Databases SQL** | #9 Relational databases | [01 — B-Tree Indexes & Query Plans](./sql/01-indexes-explain-query-plan/README.md) | Runnable SQLite/Python + Tests |
| **Databases SQL** | #9 Relational databases | [02 — MVCC Transactions & Deadlocks](./sql/02-transactions-mvcc-deadlocks/README.md) | Runnable SQLite/Python + Tests |
| **Testing & QA** | #35 Unit test automation | [01 — Property Testing & Fuzzing](./testing-qa/01-property-testing-contract-fuzzing/README.md) | `contract_fuzzer.py`, `test_contract_fuzzer.py` |
| **AI & Agents** | #13 Agents & automation | [01 — First Tool-Using AI Agent](./ai-agents/01-first-ai-agent-python/README.md) | `agent_demo.py`, `test_agent_demo.py` |
| **AI & Agents** | #13 Agents & automation | [02 — Hybrid Vector & BM25 RAG](./ai-agents/02-rag-vector-search-python/README.md) | Runnable Python + Tests |
| **Automation MCP** | #13 Agents & automation | [01 — MCP Servers (JSON-RPC 2.0)](./automation/01-mcp-servers-explained/README.md) | `mcp_server.py`, `test_mcp_server.py` |
| **Vision & OCR** | #14 Vision & biometrics | [01 — Thresholding & OCR Pipelines](./computer-vision-ocr/01-image-preprocessing-threshold-ocr/README.md) | Runnable Vision Lab + Tests |
| **Docker** | #19 Containers | [01 — Multi-Stage Dockerfiles](./docker/01-multi-stage-dockerfiles/README.md) | Runnable Audit Lab + Tests |
| **Kubernetes** | #19 Containers | [01 — Pods, Deployments & Probes](./kubernetes/01-pods-deployments-probes/README.md) | Runnable Manifest Audit + Tests |
| **DevOps CI/CD** | #38 CI/CD & release automation | [01 — GitHub Actions & Supply Chain](./devops-cicd/01-github-actions-pipelines-supply-chain/README.md) | Runnable CI Validator + Tests |
| **Cloud AWS** | #17 Cloud platforms | [01 — S3, IAM & Presigned URLs](./cloud-aws/01-s3-iam-least-privilege-presigned/README.md) | Runnable IAM Lab + Tests |
| **AppSec** | #41 Application security | [01 — OWASP API1 BOLA/IDOR](./cybersecurity/01-api-security-owasp/README.md) | `vulnerable_vs_secure_api.py`, `test_api_security.py` |
| **IAM Security** | #42 Identity & access mgmt | [02 — JWT & OAuth2 PKCE Security](./cybersecurity/02-jwt-oauth2-pkce-security/README.md) | Runnable Auth Lab + Tests |
| **Git Workflows** | #18 DevOps & platform | [01 — Rebase, Merge & Reflog](./git/01-rebase-vs-merge-conflict-recovery/README.md) | Runnable Git Lab + Tests |
| **Linux Systems** | #3 Operating systems | [01 — Processes, Signals & Pipes](./linux-shell/01-processes-signals-pipes-debugging/README.md) | Runnable POSIX Lab + Tests |
| **Networking** | #20 Networking & protocols | [01 — DNS, TLS 1.3, HTTP/2 & gRPC](./networking-protocols/01-tls-dns-http2-grpc-deep-dive/README.md) | Runnable Protocol Lab + Tests |
| **API Design** | #46 Software architecture | [01 — REST Idempotency & Rate Limits](./api-design/01-rest-idempotency-rate-limiting/README.md) | Runnable API Lab + Tests |
| **System Design** | #46 Software architecture | [01 — Monoliths vs Microservices](./system-design/01-microservices-vs-monolith/README.md) | `resilient_service_sim.py`, `test_resilience.py` |
| **System Caching** | #10 NoSQL & specialist storage | [02 — Redis Stampede Patterns](./system-design/02-redis-caching-stampede-patterns/README.md) | Runnable Cache Lab + Tests |
| **Event Streaming** | #24 Architecture & integration | [01 — Kafka, DLQs & Idempotency](./kafka-streaming/01-event-driven-kafka-dlq-idempotency/README.md) | Runnable Stream Lab + Tests |
| **Observability** | #43 Monitoring & observability | [01 — OpenTelemetry Traces & SLOs](./observability/01-opentelemetry-traces-logs-metrics/README.md) | Runnable Telemetry Lab + Tests |
