# Automation 01: MCP (Model Context Protocol) Servers Explained for Developers

> **Channel:** https://www.youtube.com/@TechThrillMatrix  
> **Track:** AI Tooling, MCP & Workflow Automation  
> **Design Family:** `academy-whiteboard`

## 1. Learning Objectives
1. Understand why **MCP (Model Context Protocol)** exists: one open JSON-RPC standard connecting AI hosts (Claude, Cursor, Antigravity, custom agents) to tools without N×M custom wrappers.
2. Implement a pure-Python JSON-RPC 2.0 MCP handler (`mcp_server.py`) supporting `initialize`, `tools/list`, and `tools/call`.
3. Verify schema discovery, tool execution, and unknown-tool error handling with `test_mcp_server.py`.

## 2. MCP vs REST APIs vs Custom Function Calling
| Approach | Best For | Limitation |
|---|---|---|
| **MCP Server** | Reusing the same tool server across multiple AI IDEs/agents | Extra protocol layer if only one tiny script uses it |
| **Plain REST API** | Browser/mobile apps & traditional microservices | Doesn't expose standardized LLM tool discovery out of the box |
| **Hardcoded Function Calling** | Single-app quick prototypes | Tightly coupled to one SDK or app |

## 3. Runnable Code & Verified Output
```sh
python mcp_server.py
python -m unittest test_mcp_server.py -v
```
Actual output:
```text
{"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2024-11-05", "serverInfo": {"name": "techthrillmatrix-demo-mcp", "version": "1.0.0"}, "capabilities": {"tools": {}}}}
{"jsonrpc": "2.0", "id": 2, "result": {"tools": [{"name": "ping_service", "description": "Check synthetic health status of a local service name.", "inputSchema": {"type": "object", "properties": {"service": {"type": "string"}}, "required": ["service"]}}]}}
{"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "{\"service\": \"orders-api\", \"status\": \"healthy\"}"}]}}
```
Tests: `test_initialize_list_and_call`, `test_unknown_tool_returns_jsonrpc_error` — **2 passed (OK)**.
