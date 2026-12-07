# JWT, OAuth2 PKCE & Refresh Token Rotation Security Lab (Tested Python Defense)

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #42:** Identity and access management | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 4-6 (Advanced) | **Prerequisites:** [`cybersecurity/01-api-security-owasp`](../../cybersecurity/01-api-security-owasp/README.md)

## Learning Objectives
- Block alg=none & signature-confusion forgeries cleanly
- Prevent OAuth authorization-code theft using PKCE S256
- Detect stolen refresh token replay and kill the entire family

## Everyday Intuition (Level 0-2 Beginner Entry)
A JWT looks encrypted to beginners, yet anyone can decode its header and payload with plain Base64 in two seconds! Even scarier: historical JWT libraries trusted the attacker-supplied alg header directly from the incoming token! Switch alg to none, strip the signature off the end, and vulnerable servers cheerfully let forged admin claims straight through! Today we build a zero-dependency HS256 JWT verifier, implement OAuth2 PKCE S256 verification, and build refresh-token replay detection that revokes stolen families on contact.

## Internal Architecture & Flow (Level 3-4)
- **1. Pin Algorithm**: Require HS256 / RS256 Server-Side
- **2. Constant-Time Verify**: hmac.compare_digest Signature
- **3. Enforce Claims**: Check exp, aud, and iss
- **1. App Secret Verifier**: Random 32-Byte Secret
- **2. Auth Request**: Sends SHA256 Challenge
- **3. Code Returned**: Even If Stolen by Redirect
- **4. Token Exchange**: Server Verifies Raw Verifier
- **Auth Server Only**: Signs With Private Key + kid
- **/.well-known/jwks.json**: Distributes Public Keys Safely
- **Microservices Verify**: Zero Shared Forging Secrets

## When to Use vs. When to Avoid (Trade-off Matrix)
| Pattern | Best For | Key Risk to Guard |
| --- | --- | --- |
| HttpOnly Secure SameSite Cookie | Web apps / BFFs | Enforce CSRF tokens on state changes |
| Short JWT + Rotating Refresh | Mobile / Multi-Service APIs | Never store refresh tokens in localStorage |
| Stateful Opaque Session ID | Instant admin kickout apps | Redis/DB lookup on every request |

## Runnable Source Files & Verification Command
- **Source & Tests:** `jwt_pkce_lab.py`, `test_jwt_pkce_lab.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python jwt_pkce_lab.py
Verified JWT claims: {'sub': 'u-42', 'aud': 'api.demo', 'iss': 'auth.demo', ...}
```

## Common Mistakes & Production Fix
### Reject Unpinned Algorithms & String == Checks
**Problematic Pattern:**
```text
header = json.loads(b64decode(parts[0]))
if header['alg'] == 'none': return claims
```
**Production-Safe Pattern:**
```text
if header.get('alg') != 'HS256': raise PermissionError('Untrusted alg')
if not hmac.compare_digest(expected_sig, sig_b64): raise PermissionError('Bad sig')
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `jwt_pkce_lab.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_jwt_pkce_lab.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does JWT, OAuth2 PKCE & Refresh Token Rotation Security Lab (Tested Python Defense) fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for JWT, OAuth2 PKCE & Refresh Token Rotation Security Lab (Tested Python Defense).

## Course Navigation
- **Prerequisites:** [`cybersecurity/01-api-security-owasp`](../../cybersecurity/01-api-security-owasp/README.md)
- **Next Lesson:** [`networking-protocols/01-tls-dns-http2-grpc-deep-dive`](../../networking-protocols/01-tls-dns-http2-grpc-deep-dive/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://www.rfc-editor.org/rfc/rfc7636
- https://www.rfc-editor.org/rfc/rfc8725
