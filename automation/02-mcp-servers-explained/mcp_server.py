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
