import unittest

from protocol_sim import DnsCache, check_grpc_deadline, simulate_http_transfer, tls13_handshake


class TestProtocolSim(unittest.TestCase):
    def test_dns_ttl_cache_hit_and_expiry(self) -> None:
        dns = DnsCache({"svc.local": ("10.0.0.15", 30)})
        self.assertEqual(dns.resolve("svc.local", 10), ("10.0.0.15", "recursive_lookup"))
        self.assertEqual(dns.resolve("svc.local", 25), ("10.0.0.15", "cache_hit"))
        self.assertEqual(dns.resolve("svc.local", 41), ("10.0.0.15", "recursive_lookup"))
        self.assertEqual(dns.upstream_queries, 2)

    def test_tls13_rejects_sni_mismatch_and_negotiates_h2(self) -> None:
        hs = tls13_handshake("api.example.com", "api.example.com", True, ("h2", "http/1.1"))
        self.assertEqual(hs["alpn"], "h2")
        self.assertEqual(hs["rtt"], "1-RTT")
        with self.assertRaises(ConnectionError):
            tls13_handshake("evil.example.com", "api.example.com", True, ("h2",))

    def test_http2_unblocks_small_assets_behind_large_bundle(self) -> None:
        assets = [("big.js", 200), ("app.css", 20), ("icons.css", 20)]
        h1 = simulate_http_transfer(assets, "http1", bandwidth_per_tick=40)
        h2 = simulate_http_transfer(assets, "http2", bandwidth_per_tick=40)
        self.assertLess(h2["small_asset_wait_ticks"], h1["small_asset_wait_ticks"])

    def test_grpc_deadline_propagation(self) -> None:
        self.assertEqual(check_grpc_deadline(300, 120), 180)
        with self.assertRaises(TimeoutError):
            check_grpc_deadline(90, 120)


if __name__ == "__main__":
    unittest.main()
