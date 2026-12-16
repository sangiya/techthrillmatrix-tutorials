# MCP Servers Explained for Developers (Build & Test a JSON-RPC Server) — Full Instructor Narration & Production Script

- **Lesson ID:** `automation-01-mcp-servers-explained`
- **Academy Category #13:** AI agents and automation (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** ai-agents/02-first-ai-agent-python

## Long Tutorial Spoken Script

### 00:00 Why MCP Exists (The N x M Integration Mess)
Before the Model Context Protocol arrived, connecting AI apps to real developer tools meant endless duplicate boilerplate. Suppose your company runs four AI clients—an IDE assistant, a chat UI, an automated triage bot, and a CLI agent—plus five internal systems like Postgres, GitHub, Jira, Slack, and monitoring. You had to maintain twenty brittle custom connectors! MCP replaces that N times M integration tax with one clean open protocol over JSON-RPC 2.0. Write an MCP server once, and every compliant AI client can discover and call your tools safely.

### 00:55 Host, Client & Server Architecture
Let's clarify the three roles in the Model Context Protocol so terminology never trips you up. First is the Host—your AI IDE, desktop assistant, or custom Python agent orchestrator. Inside the host lives the MCP Client managing structured connections. Across standard input-output or HTTP SSE sits your MCP Server—a lightweight process exposing three primitives: Tools that actions can invoke, Resources representing read-only data, and reusable Prompts. Today we focus on the workhorse of developer automation: verified MCP Tools.

### 01:55 The 3-Step MCP Lifecycle Over JSON-RPC 2.0
Under the hood, an MCP session follows three predictable JSON-RPC 2.0 steps. Step one: the client calls initialize to negotiate protocol version and declare server capabilities like tool support. Step two: the client calls tools slash list, and your server responds with exact JSON Schema definitions describing every tool's name, purpose, and required arguments. Step three: whenever the AI chooses an action, the client invokes tools slash call, and your server validates inputs and returns structured content.

### 02:50 Defining Self-Describing Tool Schemas
Look at lines eight through seventeen of mcp_server.py. Notice how clean our tool catalog is: we register ping_service inside TOOLS with a crisp description—check synthetic health status of a local service name—and a standard JSON Schema declaring type object, string property service, and required array containing service. Why invest effort in accurate descriptions and required fields? Because the AI model reads this exact JSON metadata during tools slash list to decide both when to call your tool and how to format parameters.

### 03:45 Handling initialize & tools/list Cleanly
Walk through handle_rpc on lines twenty through forty-two of mcp_server.py. Every JSON-RPC 2.0 request carries an id, method, and optional params dictionary. When method equals initialize, we return jsonrpc two point zero, echo the caller's exact req_id, declare protocolVersion 2024-11-05, report serverInfo techthrillmatrix-demo-mcp, and list tools inside capabilities. Next, when method equals tools slash list, we return an array pairing each key from TOOLS with its description and inputSchema automatically.

### 04:45 Executing tools/call & Returning Standard Content
Now check lines forty-three through fifty-seven where tools slash call executes real work. We extract tool name and arguments from params. After confirming ping_service was requested and stripping the service name string, notice lines fifty-one through fifty-seven: MCP expects results wrapped inside a content list containing typed blocks—here type text holding serialized JSON showing service orders-api and status healthy. Formatting results as standard MCP content blocks lets every IDE and agent parse responses uniformly.

### 05:45 Returning Real JSON-RPC Error Codes (Never Tracebacks!)
Why do rookie MCP servers break client apps? When an AI sends an unknown tool name, a blank service parameter, or an unsupported RPC method, rookie code raises uncaught KeyErrors that kill the stdio stream or dump stack traces into JSON! Instead, lines forty-six, fifty, and fifty-eight return official JSON-RPC 2.0 error objects: minus 32601 when a method or tool is unknown, and minus 32602 for invalid missing arguments—keeping the protocol pipe alive so the model can self-correct.

### 06:40 Automated Unit Testing for MCP Servers
Just like every other lesson in our studio, we verify both happy paths and failure cases automatically in test_mcp_server.py. First, test_initialize_list_and_call checks capabilities contain tools, confirms ping_service appears in tools slash list, and asserts calling ping_service with billing returns service billing and status healthy. Second, test_unknown_tool_returns_jsonrpc_error confirms calling missing returns a clean JSON-RPC error object instead of crashing. Running unittest completes cleanly in under a millisecond.

### 07:05 Securing Production MCP Servers Against Prompt Injection
Before exposing any local or remote MCP server to sensitive company repositories or databases, enforce three security boundaries! First, least privilege: read-only tools like log lookup or service ping belong in separate servers or profiles from destructive mutations. Second, path and query allow-listing: constrain file tools to a single approved root directory checking resolved canonical paths, and pass parameterized queries—never raw SQL execution strings from an LLM. Third, human-in-the-loop confirmation on side-effecting calls like production deploys, emails, or billing writes.

### 07:55 Choosing Local stdio vs Remote Streamable HTTP Transport
How does your Python handle_rpc core run inside a real AI IDE like VS Code, Cursor, or Antigravity? With MCP's clean transport separation, handle_rpc stays identical while switching transport in ten lines! For local developer CLI servers, read newline-delimited JSON lines from sys.stdin, invoke handle_rpc, and flush JSON replies to sys.stdout—remembering never to write debug print logs onto stdout since clients parse every stdout line as JSON-RPC! For team-shared cloud tools, serve that same handler behind authenticated HTTPS endpoints.

### 08:40 Top MCP & AI Tooling Interview Questions
Let's cover three quick interview questions on Model Context Protocol architecture. Question one: why does MCP separate tools/list discovery from tools/call execution? Because dynamic discovery keeps agent hosts decoupled—you can upgrade or add backend tools without rebuilding client apps. Question two: why log only to stderr on stdio MCP servers? Because stdout carries the framed JSON-RPC wire protocol, and stray debug prints corrupt client parsing immediately. Question three: what's the difference between Tools and Resources? Tools execute actions on model request; Resources expose structured read-only context.

### 07:35 When to Use MCP vs REST APIs vs CLI
One frequent architectural mistake: teams ask whether they should tear down their REST APIs and replace everything with MCP. Never! Keep REST or GraphQL for web browsers, mobile clients, and public developer APIs. Keep CLIs for fast human terminal workflows and CI pipelines. Layer a focused MCP server on top specifically when you want AI coding assistants and agents to discover approved tools dynamically, inspect parameter schemas, and run guarded operations.

### 08:05 Packaging & Registering Your MCP Server Inside Modern AI Tools
Once handle_rpc and your unit tests pass locally, how do developers actually hook your MCP server into real tools like VS Code, Claude Desktop, or Antigravity? You add a tiny five-line JSON entry in your client's MCP configuration file declaring the command—for example python—and arguments pointing to mcp_server.py. When your editor starts up, it launches that local subprocess cleanly, sends initialize over stdin, calls tools/list to populate available agent actions automatically, and enforces permissions before executing tools/call. One clean fifty-line Python script now works across every MCP-compatible client without rewriting a single wrapper!

### 08:25 Production Guardrails & Practice Exercise
Your next hands-on step: extend mcp_server.py with a second tool called list_services that returns an explicit allow-listed inventory of healthy services, advertise it inside TOOLS, and write a new unit test in test_mcp_server.py covering both valid calls and empty argument validation errors. Before exposing any real MCP server in production, never wire destructive delete actions without explicit user confirmation, validate every schema field strictly, and keep test coverage green.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: MCP Explained in 30 Seconds (USB-C for AI)
**Hook:** Think of MCP as USB-C for AI agents!
Think of MCP—Model Context Protocol—as USB-C for AI agents. Without MCP, every AI app needs custom glue code to talk to GitHub, Postgres, or internal APIs. With MCP, you expose tools once using JSON-RPC initialize, tools/list, and tools/call—and any MCP-compatible AI client plugs straight in!

### Short 2: The 3 JSON-RPC Methods Every MCP Server Needs
**Hook:** An MCP server is simpler than you think!
An MCP server is way simpler than you think—it is just JSON-RPC 2.0 with three core methods: initialize to handshake capabilities, tools/list to send JSON schemas describing your tools, and tools/call to run the validated tool safely. Master those three and you can build any MCP integration!

### Short 3: MCP vs REST API: When to Use Each
**Hook:** Don't replace your REST APIs with MCP!
Should you replace your REST APIs with MCP? Never! Keep REST or GraphQL for web frontends, mobile apps, and public developer traffic. Layer an MCP server on top specifically when you want AI agents and coding IDEs to discover tools dynamically and call them with strict JSON schemas!

### Short 4: Stop Crashing Your MCP Server on Bad AI Inputs!
**Hook:** One missing parameter shouldn't kill your MCP server!
If an AI model calls your MCP tool with a typo in the tool name or a blank string argument, throwing an uncaught KeyError breaks the whole stdio JSON-RPC connection! Instead, return standard JSON-RPC errors—minus 32601 for unknown tools and minus 32602 for invalid params—so the AI can recover!

### Short 5: How JSON inputSchema Stops AI Tool Hallucinations
**Hook:** The secret to reliable MCP tools lives inside tools/list!
Why does an AI pick the right arguments on one MCP server and guess wildly on another? Look at inputSchema inside tools slash list! Clear tool descriptions, typed string properties, and an explicit required array act like documentation written straight for the LLM planner!

### Short 6: The #1 Bug Breaking Local stdio MCP Servers (stdout vs stderr)
**Hook:** One print() statement breaks your entire Python MCP server!
Why did your local Python MCP server fail inside VS Code or Claude Desktop even though it ran in terminal? Look at stdout! In stdio MCP transport, EVERY newline written to stdout must be valid JSON-RPC! One stray debug print kills client parsing. Send all debug logs strictly to sys.stderr!

### Short 7: MCP Tools vs Resources: Stop Mixing Them Up
**Hook:** MCP has Tools AND Resources—here is the difference!
MCP servers expose both Tools and Resources—know when to build each! Resources are read-only context feeds like docs, schemas, or files an AI host can attach cleanly. Tools are executable actions like querying an API, creating a ticket, or pinging a service. Read context via Resources; act safely via Tools!

### Short 8: 3 Security Rules Before Shipping Any MCP Server
**Hook:** Never give an AI agent raw root access through MCP!
Before hooking an MCP server up to production repositories or databases, enforce three guardrails: split read-only diagnostics from write tools, lock file and database inputs behind explicit allow-lists rather than raw shell strings, and require human confirmation for destructive operations!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`mcp_server.py`)
```python
"""Minimal JSON-RPC 2.0 MCP (Model Context Protocol) tool server example."""
from __future__ import annotations

import json
from typing import Any


TOOLS = {
    "ping_service": {
        "description": "Check synthetic health status of a local service name.",
        "inputSchema": {
            "type": "object",
            "properties": {"service": {"type": "string"}},
            "required": ["service"],
        },
    }
}


def handle_rpc(request: dict[str, Any]) -> dict[str, Any]:
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params", {})

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "serverInfo": {"name": "techthrillmatrix-demo-mcp", "version": "1.0.0"},
                "capabilities": {"tools": {}},
            },
        }
    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [{"name": k, **v} for k, v in TOOLS.items()]
            },
        }
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments", {})
        if name != "ping_service":
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {name}"}}
        service = str(args.get("service", "")).strip()
        if not service:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": "Missing service argument"}}
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [{"type": "text", "text": json.dumps({"service": service, "status": "healthy"})}]
            },
        }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


if __name__ == "__main__":
    for msg in (
        {"jsonrpc": "2.0", "id": 1, "method": "initialize"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "ping_service", "arguments": {"service": "orders-api"}}},
    ):
        print(json.dumps(handle_rpc(msg)))
```

**Line-by-Line Explanation:**
- **Line 8 (`TOOLS`):** Sets up the structured data or rule configuration used by the demo.
- **Line 20 (`handle_rpc`):** Defines the core reusable function for this practical lab.
- **Line 21 (`req_id`):** Sets up the structured data or rule configuration used by the demo.
- **Line 22 (`method`):** Sets up the structured data or rule configuration used by the demo.
- **Line 23 (`params`):** Sets up the structured data or rule configuration used by the demo.
- **Line 25 (`if method == "initialize":`):** Applies the safety guardrail or business rule check before continuing.
