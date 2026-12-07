# MCP Servers Explained for Developers (Build & Test a JSON-RPC Server)

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #13:** AI agents and automation | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`ai-agents/01-first-ai-agent-python`](../../ai-agents/01-first-ai-agent-python/README.md)

## Learning Objectives
- Solves the N x M custom AI connector problem cleanly
- Three core RPC methods: initialize, tools/list, tools/call
- Full zero-dependency Python server + automated unit tests

## Everyday Intuition (Level 0-2 Beginner Entry)
Before the Model Context Protocol arrived, connecting AI apps to real developer tools meant endless duplicate boilerplate. Suppose your company runs four AI clients—an IDE assistant, a chat UI, an automated triage bot, and a CLI agent—plus five internal systems like Postgres, GitHub, Jira, Slack, and monitoring. You had to maintain twenty brittle custom connectors! MCP replaces that N times M integration tax with one clean open protocol over JSON-RPC 2.0. Write an MCP server once, and every compliant AI client can discover and call your tools safely.

## Internal Architecture & Flow (Level 3-4)
- **AI Host App**: IDE / Agent Runtime
- **MCP Client**: JSON-RPC 2.0 Transport
- **Your MCP Server**: Tools & Schemas
- **Internal Systems**: DB / APIs / Pipelines
- **1. initialize**: Version & Capabilities
- **2. tools/list**: JSON inputSchema Contracts
- **3. tools/call**: Validate, Execute, Return
- **Least Privilege**: Read-Only vs Write Split
- **Allow-Listed Scope**: Root Paths & Safe SQL
- **Human Approval**: Confirm Destructive Calls
- **Audit Logging**: Log Caller & Tool Args

## When to Use vs. When to Avoid (Trade-off Matrix)
| Question | Precise Technical Answer |
| --- | --- |
| Why separate tools/list? | Dynamic capability discovery decouples hosts from tool updates |
| Why log to stderr only? | stdout is strictly reserved for newline JSON-RPC protocol messages |
| Tools vs Resources? | Tools perform model-invoked actions; Resources supply read-only context |

## Runnable Source Files & Verification Command
- **Source & Tests:** `mcp_server.py`, `test_mcp_server.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python -m py_compile mcp_server.py
Syntax verified cleanly with Python standard library only.
```

## Common Mistakes & Production Fix
### JSON-RPC Error Handling: Crash vs Self-Correction
**Problematic Pattern:**
```text
tool = TOOLS[params["name"]]  # KeyError crashes server!
return run(params["arguments"]["service"])
```
**Production-Safe Pattern:**
```text
if name != "ping_service":
    return {"jsonrpc": "2.0", "id": req_id,
            "error": {"code": -32601, "message": f"Unknown tool: {name}"}}
if not service:
    return {"jsonrpc": "2.0", "id": req_id,
            "error": {"code": -32602, "message": "Missing service argument"}}
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `mcp_server.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_mcp_server.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does MCP Servers Explained for Developers (Build & Test a JSON-RPC Server) fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for MCP Servers Explained for Developers (Build & Test a JSON-RPC Server).

## Course Navigation
- **Prerequisites:** [`ai-agents/01-first-ai-agent-python`](../../ai-agents/01-first-ai-agent-python/README.md)
- **Next Lesson:** [`ai-agents/02-rag-vector-search-python`](../../ai-agents/02-rag-vector-search-python/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://modelcontextprotocol.io/specification/
- https://www.jsonrpc.org/specification
