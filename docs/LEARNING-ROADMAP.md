# TechThrillMatrix Learning Roadmap

The lesson-by-lesson order for every subject is in the [full course plan](./COURSE-PLAN.md).

Start with the question a first-time student can answer in their own words. Each subject then moves through a worked example, guided practice and independent application. Follow the [lesson links in each syllabus](#subject-teaching-plans) and read the study notes alongside the lecture.

## How chapters are taught

1. Open with an everyday problem and a short roadmap. Define every term that appears in the first diagram.
2. Show one example from start to finish. Keep the narration and the visual on the same object, action or comparison.
3. Repeat the task as a guided lab. Give learners the input, steps, expected output and one check they can run.
4. Ask learners to explain the result, then give them one small variation to try independently.
5. Close with a recap and a reason for the next chapter. Each Short teaches one takeaway and ends on a dedicated closing screen.

The local video library starts with Chapter 1 for all 21 subjects. Later chapters follow after the introductions.

## Subject teaching plans

These plans describe the full teaching sequence. The [authored chapter inventory](#authored-chapter-inventory) shows the 48 lesson packages currently on disk. Foundations or practice listed between authored chapters identify material to cover in notes, exercises or future lectures.

| Subject | Where to start | What to teach next | Independent practice |
| --- | --- | --- | --- |
| [AI agents](../ai-agents/README.md) | Compare a chatbot that answers a question with an assistant that can use a calculator. | Walk through one tool call, then add an allowlist, a stop condition and an approval step. Introduce document retrieval and source citations after the tool loop is clear. | Build a small handbook assistant and explain which answers require a source or human review. |
| [API design](../api-design/README.md) | Use a restaurant order to explain the person making a request, the menu and the response. | Read a JSON response, send a second request and interpret status codes. Add validation, duplicate-request handling and rate limits after a basic request succeeds. | Sketch and test an order API that safely handles a repeated submission. |
| [Automation and MCP](../automation/README.md) | Turn a repeated checklist into a workflow with a trigger, input, action and result. | Build a repeatable file task, introduce explicit tool inputs and then distinguish MCP resources, tools and prompts. Add review before an action changes data. | Build a local document helper with one read-only tool and a written success check. |
| [Cloud computing and AWS](../cloud-aws/README.md) | Compare buying a server with renting computing and storage by use. | Read a simple cloud diagram and learn compute, storage, regions, accounts and the shared responsibility model. Introduce identity and narrow permissions before time-limited access. | Design a document-sharing flow and explain who can read each object and for how long. |
| [Computer vision and OCR](../computer-vision-ocr/README.md) | Compare reading a sharp printed receipt with reading a blurry photo of it. | Explain pixels and the difference between finding text and recognizing it. Compare an original image, a cleaned copy and the recognized text before measuring common errors. | Prepare a small set of synthetic receipts and report the errors that remain after preprocessing. |
| [Cybersecurity](../cybersecurity/README.md) | Use a locked filing cabinet to introduce assets, access and accountability. | Separate authentication from authorization, then study permissions, validation and logging in a defensive example. Follow with token lifetimes and the purpose of OAuth and PKCE. | Write an access policy for a sample app and review the tests that enforce it. |
| [DevOps and CI/CD](../devops-cicd/README.md) | Follow a change from a student's laptop to a team checklist and a released version. | Introduce commits, automated checks and build artifacts. Compare delivery and deployment, then add release approvals, reproducible builds and rollback. | Draw and test a local release pipeline with a failing check and a rollback plan. |
| [Docker](../docker/README.md) | Explain why the same app behaves differently on two computers. | Walk through Dockerfile, image and container in that order. Build and run a small app, explain port mapping, then split the build and runtime stages and compare size. | Build two images for the same app and explain what each runtime image contains. |
| [React frontend](../frontend-react/README.md) | Use a shopping list to explain what the page shows and what changes when a user clicks. | Build a component, pass it information, add state and handle an event. Introduce asynchronous requests only after learners can trace an ordinary state update. | Build a small search interface that shows loading, empty, result and error states. |
| [Git](../git/README.md) | Start by comparing copies of a school report with named checkpoints in a project. | Read status, stage a change and commit it. Inspect history, branch and merge a small change, then explain when a team may use rebase and recovery commands. | Create a branch in a practice repository, resolve a conflict and explain the final history. |
| [Java](../java/README.md) | Write and run a tiny program and explain what the compiler and runtime each do. | Use variables, decisions, loops, methods and classes in short practice exercises. Introduce records, streams and optionals before comparing concurrent tasks and virtual threads. | Build a command-line library tool, then explain which work benefits from concurrency. |
| [Kafka and event streaming](../kafka-streaming/README.md) | Follow the events a shop records from order placed to order delivered. | Distinguish events from requests, then introduce topics, partitions, offsets and consumers. Explain replay and duplicate handling before delivery guarantees and failure queues. | Trace an order across a small stream and show how a duplicate event is handled once. |
| [Kubernetes](../kubernetes/README.md) | Explain the work involved in keeping several copies of an app available. | Start with containers, then learn pods, deployments, services and the desired-state loop. Compare readiness and liveness only after showing how a service reaches a running pod. | Read a small deployment and predict how it responds to an unhealthy app. |
| [Linux and the shell](../linux-shell/README.md) | Use a room-and-folder analogy to introduce the terminal, files and paths. | Navigate a disposable workspace and read a file. Explain standard input, output and errors, then combine tools with pipes and investigate a running process. | Use a practice text file and a pipeline to summarize its contents, then explain each command. |
| [Networking and internet protocols](../networking-protocols/README.md) | Follow a browser from typing an address to receiving a page. | Explain local networks, IP addresses, ports and DNS before following a basic HTTP exchange. Compare secure transport and newer protocols once that exchange is clear. | Label a request timeline and identify which step a simple failure belongs to. |
| [Observability](../observability/README.md) | Compare investigating a late delivery with diagnosing a slow application. | Read one log, one time series and one request trace. Correlate them using a shared identifier, then introduce service objectives and alert thresholds. | Investigate a slow example request and explain which signal narrows down the cause. |
| [Python](../python/README.md) | Start with a tiny program that takes an input and produces an answer. | Practice variables, lists, functions and errors. Add automated checks, then compare synchronous and asynchronous work before validating data at an API boundary. | Build a small data-processing program and explain how it handles invalid input. |
| [Spring Boot](../spring-boot/README.md) | Show how a small service receives an order and returns an answer. | Review basic Java and HTTP, then wire a controller and a service. Add validation, persistence and a transaction only after a request works end to end. | Build a small order service and explain what happens when a write cannot complete. |
| [SQL and databases](../sql/README.md) | Turn a paper class register into a table and ask one concrete question about it. | Practice SELECT, filters and ordering, then add grouping and joins on small tables. Explain indexes after learners can read a query and transactions after they can reason about a write. | Write and verify queries for a library database, including a transaction that can be rolled back. |
| [System design](../system-design/README.md) | Translate a student's request for a library app into users, requirements and a simple diagram. | Estimate load and draw a single-service design first. Add alternatives one at a time, then compare where caching and service boundaries help and where they add operational work. | Present a design for a small library app with a capacity assumption, failure scenario and decision record. |
| [Software testing and QA](../testing-qa/README.md) | Compare checking that a calculator works with explaining how you know it works. | Define expected behavior and practice normal, edge and invalid inputs. Separate unit, integration and contract checks before introducing generated test data. | Write a test matrix for a small app and demonstrate a check that fails before a fix. |

## Authored chapter inventory

- **Ai Agents:** `ai-agents/01-what-is-ai-agents-introduction` -> `ai-agents/02-first-ai-agent-python` -> `ai-agents/03-rag-vector-search-python`
- **Api Design:** `api-design/01-what-is-api-rest-introduction` -> `api-design/02-rest-idempotency-rate-limiting`
- **Automation:** `automation/01-what-is-automation-mcp-introduction` -> `automation/02-mcp-servers-explained`
- **Cloud Aws:** `cloud-aws/01-what-is-cloud-computing-aws-introduction` -> `cloud-aws/02-s3-iam-least-privilege-presigned`
- **Computer Vision Ocr:** `computer-vision-ocr/01-what-is-computer-vision-ocr-introduction` -> `computer-vision-ocr/02-image-preprocessing-threshold-ocr`
- **Cybersecurity:** `cybersecurity/01-what-is-cybersecurity-introduction` -> `cybersecurity/02-api-security-owasp` -> `cybersecurity/03-jwt-oauth2-pkce-security`
- **Devops Cicd:** `devops-cicd/01-what-is-devops-cicd-introduction` -> `devops-cicd/02-github-actions-pipelines-supply-chain`
- **Docker:** `docker/01-what-is-docker-introduction` -> `docker/02-multi-stage-dockerfiles`
- **Frontend React:** `frontend-react/01-what-is-frontend-react-introduction` -> `frontend-react/02-state-rendering-race-conditions`
- **Git:** `git/01-what-is-git-version-control-introduction` -> `git/02-rebase-vs-merge-conflict-recovery`
- **Java:** `java/01-hello-java` -> `java/02-records-streams-optionals` -> `java/03-virtual-threads-structured-concurrency`
- **Kafka Streaming:** `kafka-streaming/01-what-is-event-streaming-kafka-introduction` -> `kafka-streaming/02-event-driven-kafka-dlq-idempotency`
- **Kubernetes:** `kubernetes/01-what-is-kubernetes-introduction` -> `kubernetes/02-pods-deployments-probes`
- **Linux Shell:** `linux-shell/01-what-is-linux-terminal-introduction` -> `linux-shell/02-processes-signals-pipes-debugging`
- **Networking Protocols:** `networking-protocols/01-how-the-internet-works-networking-introduction` -> `networking-protocols/02-tls-dns-http2-grpc-deep-dive`
- **Observability:** `observability/01-what-is-observability-introduction` -> `observability/02-opentelemetry-traces-logs-metrics`
- **Python:** `python/01-what-is-python-introduction` -> `python/02-async-asyncio-concurrency` -> `python/03-pydantic-type-safe-apis`
- **Spring Boot:** `spring-boot/01-what-is-spring-boot-introduction` -> `spring-boot/02-di-transactions-rest-architecture`
- **Sql:** `sql/01-what-is-sql-databases-introduction` -> `sql/02-indexes-explain-query-plan` -> `sql/03-transactions-mvcc-deadlocks`
- **System Design:** `system-design/01-what-is-system-design-introduction` -> `system-design/02-microservices-vs-monolith` -> `system-design/03-redis-caching-stampede-patterns`
- **Testing Qa:** `testing-qa/01-what-is-software-testing-qa-introduction` -> `testing-qa/02-property-testing-contract-fuzzing`
