"""DNS TTL Resolver, TLS 1.3 1-RTT Handshake & HTTP/2 Multiplexing vs HTTP/1.1 HoL Lab.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import hashlib


@dataclass
class DnsRecord:
    ip: str
    expires_at: int


class DnsCache:
    def __init__(self, upstream: dict[str, tuple[str, int]]) -> None:
        self.upstream = upstream
        self.cache: dict[str, DnsRecord] = {}
        self.upstream_queries = 0

    def resolve(self, host: str, now: int) -> tuple[str, str]:
        rec = self.cache.get(host)
        if rec and now < rec.expires_at:
            return rec.ip, "cache_hit"
        if host not in self.upstream:
            raise KeyError(f"NXDOMAIN: {host}")
        ip, ttl = self.upstream[host]
        self.upstream_queries += 1
        self.cache[host] = DnsRecord(ip=ip, expires_at=now + ttl)
        return ip, "recursive_lookup"


def tls13_handshake(client_sni: str, cert_san: str, cert_valid: bool, alpn_offered: tuple[str, ...]) -> dict[str, str]:
    if not cert_valid or client_sni != cert_san:
        raise ConnectionError(f"TLS_ALERT_BAD_CERTIFICATE: sni={client_sni} san={cert_san} valid={cert_valid}")
    negotiated = "h2" if "h2" in alpn_offered else "http/1.1"
    session_secret = hashlib.sha256(f"{client_sni}:{negotiated}:tls1.3".encode()).hexdigest()[:16]
    return {"version": "TLSv1.3", "rtt": "1-RTT", "alpn": negotiated, "session_key": session_secret}


def simulate_http_transfer(assets: list[tuple[str, int]], mode: str = "http2", bandwidth_per_tick: int = 40) -> dict[str, int]:
    """Compare HTTP/1.1 single-connection sequential HoL vs HTTP/2 interleaved streams."""
    if mode == "http1":
        ticks = 0
        for _, size in assets:
            ticks += (size + bandwidth_per_tick - 1) // bandwidth_per_tick
        return {"mode": 1, "total_ticks": ticks, "small_asset_wait_ticks": ticks}

    remaining = {name: size for name, size in assets}
    ticks = 0
    small_done_at = 0
    while any(v > 0 for v in remaining.values()):
        ticks += 1
        active = [k for k, v in remaining.items() if v > 0]
        share = max(1, bandwidth_per_tick // len(active))
        for k in active:
            remaining[k] = max(0, remaining[k] - share)
            if k.endswith(".css") and remaining[k] == 0 and small_done_at == 0:
                small_done_at = ticks
    return {"mode": 2, "total_ticks": ticks, "small_asset_wait_ticks": small_done_at}


def check_grpc_deadline(remaining_ms: int, hop_budget_ms: int) -> int:
    if remaining_ms <= hop_budget_ms:
        raise TimeoutError(f"DEADLINE_EXCEEDED: remaining={remaining_ms}ms <= hop={hop_budget_ms}ms")
    return remaining_ms - hop_budget_ms


if __name__ == "__main__":
    dns = DnsCache({"api.techthrill.dev": ("203.0.113.42", 60)})
    print("dns_t0:", dns.resolve("api.techthrill.dev", now=100))
    print("dns_t30:", dns.resolve("api.techthrill.dev", now=130))
    print("tls_ok:", tls13_handshake("api.techthrill.dev", "api.techthrill.dev", True, ("h2", "http/1.1")))
    assets = [("hero_bundle.js", 200), ("critical.css", 20), ("theme.css", 20)]
    print("http1_single_conn:", simulate_http_transfer(assets, "http1"))
    print("http2_multiplexed:", simulate_http_transfer(assets, "http2"))
    print("grpc_remaining_after_hop:", check_grpc_deadline(500, 140))
