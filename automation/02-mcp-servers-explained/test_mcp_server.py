import json
import unittest
from mcp_server import handle_rpc


class McpServerTests(unittest.TestCase):
    def test_initialize_list_and_call(self):
        init_res = handle_rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertIn("tools", init_res["result"]["capabilities"])

        list_res = handle_rpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual(list_res["result"]["tools"][0]["name"], "ping_service")

        call_res = handle_rpc({
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "ping_service", "arguments": {"service": "billing"}},
        })
        payload = json.loads(call_res["result"]["content"][0]["text"])
        self.assertEqual(payload, {"service": "billing", "status": "healthy"})

    def test_unknown_tool_returns_jsonrpc_error(self):
        res = handle_rpc({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "missing"}})
        self.assertIn("error", res)


if __name__ == "__main__":
    unittest.main()
