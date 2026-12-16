# DNS TTL, TLS 1.3, HTTP/2 Multiplexing & gRPC Deadlines — Full Instructor Narration & Production Script

- **Lesson ID:** `networking-protocols-01-tls-dns-http2-grpc-deep-dive`
- **Academy Category #20:** Networking and protocols (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** linux-shell/02-processes-signals-pipes-debugging

## Long Tutorial Spoken Script

### 00:00 What Actually Happens When One API Call Crosses the Network
A single API request feels instantaneous—until a stale DNS TTL breaks failover, repeated TLS handshakes burn 200 milliseconds per microservice call, HTTP/1.1 head-of-line blocking stalls small assets behind a huge JavaScript bundle, or a missing gRPC deadline triggers a cascading retry storm! Today inside protocol_sim.py, we model recursive DNS TTL caching, TLS 1.3 1-RTT ALPN negotiation, HTTP/2 stream multiplexing, and strict hop-by-hop gRPC deadline propagation.

### 00:48 Walking Down the Modern Request Wire Stack
Trace every layer before a single byte of JSON or Protobuf reaches your application handler. First, DNS caches resolve hostnames locally until their Time-To-Live expires. Second, TCP and TLS 1.3 complete encrypted key exchange in ONE round-trip while verifying Server Name Indication against certificate SAN fields and negotiating h2 via ALPN. Third, HTTP/2 splits requests into independent multiplexed streams over ONE connection, and gRPC propagates remaining millisecond deadlines so timed-out trees abort early.

### 01:42 DNS TTL Tradeoffs & How TLS 1.3 Eliminates an Extra Round-Trip
Two protocol upgrades dramatically change production performance. Look at DNS TTL: setting a 24-hour TTL keeps cache hits near 100%, yet traps users hitting dead IPs during urgent failover; lowering TTL to 30 or 60 seconds enables fast recovery. Then look at TLS 1.3 versus TLS 1.2: TLS 1.3 drops weak legacy RSA ciphers, mandates forward-secret Ephemeral Diffie-Hellman key shares inside ClientHello, and completes encryption in ONE round-trip—saving 50+ milliseconds over WAN links!

### 02:36 Modeling DNS TTL Expiry & TLS 1.3 ALPN Handshake in Python
Inspect DnsCache and tls13_handshake inside protocol_sim.py. Calling dns.resolve at t0 executes a recursive upstream lookup and caches the entry for 60 seconds, so t30 hits zero upstream queries via cache_hit. Meanwhile, tls13_handshake verifies cert validity plus exact SNI-to-SAN hostname match before selecting h2 over http/1.1 via ALPN. Running the demo shows TLSv1.3 1-RTT upgrading cleanly to h2 in one handshake!

### 03:32 Solving HTTP/1.1 Head-of-Line Blocking With HTTP/2 Streams
Watch what happens in simulate_http_transfer when transferring one 200-unit JavaScript hero bundle ahead of two tiny 20-unit critical CSS stylesheets. Over a single HTTP/1.1 connection, those small CSS files wait sequentially behind the giant JS payload—all 7 network ticks before rendering finishes! Under HTTP/2 multiplexed framing, binary chunks interleave concurrently on shared TCP bandwidth, so both critical CSS stylesheets complete at tick 2 instead of tick 7!

### 04:28 Why Every Microservice Needs End-to-End gRPC Deadlines
Now look at TCP head-of-line limits plus gRPC deadline propagation in protocol_sim.py. Notice one nuance: HTTP/2 eliminates APPLICATION head-of-line blocking, while HTTP/3 QUIC removes TRANSPORT packet-loss stalling across streams! Inside gRPC over HTTP/2, setting a 500-millisecond ingress deadline passes remaining time downstream. After hop one burns 140ms, only 360ms passes onward—so if hop two needs more than 360ms, DEADLINE_EXCEEDED cancels wasted database work automatically!

### 05:25 Why Long-Lived HTTP/2 Connections Need Load Balancer Awareness
Beware ONE famous gRPC/HTTP2 Kubernetes pitfall! Because HTTP/2 multiplexes thousands of RPC calls over ONE long-lived persistent TCP connection, naive Kubernetes L4 ClusterIP kube-proxy balances connections ONCE at TCP open—sending 100 percent of traffic from pod A straight to a single backend replica even when five replicas scale up! Fix this using L7 Envoy/service-mesh load balancing, headless DNS client-side round-robin, or max_connection_age rotation.

### 06:18 Verifying DNS Cache, TLS 1.3 & HTTP/2 Multiplexing via Unit Tests
Examine test_protocol_sim.py checking all four protocol layers automatically. First, test_dns_ttl_cache_hit_and_expiry confirms cache hits inside TTL and clean upstream refresh at t41. Second, test_tls13_rejects_sni_mismatch_and_negotiates_h2 ensures evil.example.com triggers ConnectionError immediately. Third, test_http2_unblocks_small_assets proves small CSS wait time beats HTTP/1.1 strictly, and test_grpc_deadline_propagation asserts exact timeout cancellation across 4 passing tests!

### 07:05 Protocol Selection Matrix: HTTP/1.1 vs HTTP/2 vs HTTP/3 QUIC vs gRPC
Keep this protocol matrix ready for backend and edge system reviews. Choose HTTP/2 with TLS 1.3 for public REST APIs and multiplexed browser delivery over stable fiber networks. Add HTTP/3 over QUIC at your CDN edge for flaky mobile 4G/5G networks where single TCP packet loss stalls all HTTP/2 streams. Choose gRPC over HTTP/2 for typed internal service-to-service RPCs needing strict protobuf contracts, bidirectional streaming, and propagated deadlines.

### 07:55 Top Cloud Networking & Protocol Interview Questions
Answer these three classic networking interview questions with precision. Question one: does HTTP/2 completely solve head-of-line blocking? Only at the HTTP layer—one dropped TCP segment still pauses ALL HTTP/2 streams at kernel level until retransmitted, which HTTP/3 QUIC solves! Question two: why prefer gRPC deadlines over local fixed timeouts? Because deadlines subtract elapsed upstream wait across hops instead of letting dead requests keep running! Question three: why enable TLS ALPN? To negotiate h2 cleanly during handshake with zero extra RTT.

### 08:42 Connection Pooling & Keep-Alive Tuning Inside Clients
Remember one practical optimization worth hundreds of milliseconds at p95: reuse persistent HTTP connection pools with keep-alive enabled! Creating a fresh client session per request forces repeated DNS queries, TCP SYN-ACK handshakes, and TLS negotiation on every single call. Worse, under burst traffic, ephemeral source ports exhaust TIME_WAIT sockets fast! Reuse a single singleton httpx, Go Transport, or gRPC channel pool sized properly to concurrency.

### 08:52 Service-to-Service Mutual TLS (mTLS) & Short-Lived SPIFFE Certs
Standard TLS proves the server's identity to the caller—yet inside microservice meshes, internal APIs need to authenticate CALLERS too! Mutual TLS requires BOTH client AND server to present cryptographically signed X.509 certificates during the 1-RTT TLS 1.3 handshake. Service meshes like Istio and SPIRE rotate short-lived workload certs automatically every few hours so compromised containers cannot spoof billing identities across VPC networks.

### 09:18 TCP Slow Start, BBR Congestion Control & HTTP/2 Flow Windows
Ever wondered why even tiny ten-kilobyte RPCs can stall briefly during burst spikes over cross-continent links? HTTP/2 enforces both stream-level AND connection-level flow control windows alongside kernel TCP congestion windows! Tuning initial HTTP/2 window sizes for high-latency long-fat pipes alongside modern BBR congestion control prevents artificial receiver stalls when moving gigabytes over clean WAN fiber.

### 09:42 Cutting Edge Reconnect Costs With TLS 1.3 Session Tickets
One sharp security balance at global edges: TLS 1.3 session resumption lets returning mobile clients skip full asymmetric Diffie-Hellman key exchange! Pair session tickets cleanly with strict non-idempotent POST protection so unsafe payment mutations NEVER ride inside early 0-RTT packets where network replay attacks remain theoretically possible—reserving 0-RTT strictly for safe idempotent GET queries!

### 09:20 Hands-On Networking Challenge & Checklist
Extend protocol_sim.py in the tutorials repo as your next challenge: simulate a single dropped TCP packet during HTTP/2 transfer slowing all active streams simultaneously versus QUIC independent UDP streams finishing CSS even when the JS stream retransmits, and assert the difference in unit tests! Respect DNS TTL failovers, enforce TLS 1.3 SNI/SAN validation, multiplex HTTP/2 streams, propagate gRPC deadlines, and subscribe to TechThrillMatrix for more network systems tutorials.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why TLS 1.3 Cuts Handshake Latency in Half!
**Hook:** How did TLS 1.3 save an entire network round-trip?
Old TLS 1.2 required TWO round-trips before sending encrypted data—waiting for server cipher choice first! TLS 1.3 sends your Diffie-Hellman key share inside the VERY FIRST ClientHello message, finishing full encrypted setup in ONE round-trip (1-RTT).

### Short 2: Why gRPC Load Balancing Fails Inside Kubernetes by Default!
**Hook:** Scaled backend pods to 5, yet gRPC still hits ONLY ONE pod?
Standard Kubernetes Service uses L4 TCP balancing! Because gRPC uses long-lived persistent HTTP/2 TCP sockets, L4 sends EVERY RPC call down that single sticky socket! Fix it using L7 proxies like Envoy/Linkerd or setting max_connection_age.

### Short 3: HTTP/2 Did NOT Fix Head-of-Line Blocking—Here Is What Did!
**Hook:** Wait: HTTP/2 has multiplexed streams, so why does packet loss still stall it?
HTTP/2 multiplexes multiple streams inside ONE single OS TCP socket! Drop ONE TCP packet on flaky 4G mobile and the kernel pauses ALL HTTP/2 streams waiting for retransmission! HTTP/3 switches to UDP-based QUIC so each stream recovers independently.

### Short 4: Always Propagate gRPC Deadlines—Never Bare Local Timeouts!
**Hook:** User gave up 2 seconds ago—so why is your DB still running?
If API Gateway waits 500ms, passes a request to Service B with a brand-new 2-second timeout, and Service B triggers heavy SQL, your backend melts doing zombie work nobody wants! Propagate remaining gRPC deadlines hop-by-hop so late work cancels early.

### Short 5: Why Lowering DNS TTL Before Migrations Saves Outages!
**Hook:** Switching server IPs tonight during a big DNS cutover?
If your A-record TTL sits at 86400 seconds (24 hours), recursive ISP resolvers keep serving your DEAD old IP for a full day! Lower DNS TTL to 60 seconds 24 hours BEFORE migrating—then switch IPs smoothly in under one minute.

### Short 6: Opening a New HTTP Client Inside Loops Kills Throughput!
**Hook:** Why is calling a fast microservice taking 180ms per item?
Instantiating a fresh requests or httpx client inside every request or loop discards connection keep-alive—forcing repeated TCP handshakes, TLS encryption, and TIME_WAIT port exhaustion! Share ONE persistent pooled client across your worker.

### Short 7: How ALPN Upgrades HTTPS Straight Into HTTP/2 Zero-RTT!
**Hook:** How do browsers know if your server speaks HTTP/2 or HTTP/1.1?
Through ALPN (Application-Layer Protocol Negotiation) tucked right inside the TLS ClientHello! The client sends ['h2', 'http/1.1'] during encrypted handshake setup, and the server locks in 'h2' immediately with ZERO extra round-trip messages.

### Short 8: Watch Small Critical CSS Race Ahead Under HTTP/2!
**Hook:** Why did HTTP/2 unblock small stylesheets 3.5x faster?
On one HTTP/1.1 socket, tiny critical CSS must sit waiting behind a giant JS bundle until tick 7! HTTP/2 slices all three payloads into interleaved frames on the same socket, delivering critical CSS at tick 2 immediately.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`protocol_sim.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 19 (`__init__`):** Defines the core reusable function for this practical lab.
- **Line 20 (`self.upstream`):** Sets up the structured data or rule configuration used by the demo.
- **Line 21 (`self.cache: dict[str, DnsRecord]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 22 (`self.upstream_queries`):** Sets up the structured data or rule configuration used by the demo.
- **Line 24 (`resolve`):** Defines the core reusable function for this practical lab.
- **Line 25 (`rec`):** Sets up the structured data or rule configuration used by the demo.
