# Token Security: Verify JWTs, Bind OAuth Exchanges and Rotate Sessions

## What we will learn

A badge tells a service who is calling if the service verifies it. Today we will check a signed token, bind an authorization exchange and follow a refresh session as it changes.

## Read token parts

A signed JWT has a header, claims and a signature. Readable claims should never carry secrets. The service verifies the signature before using claims to make decisions.

## Check before trusting

Choose the accepted signing algorithm in server configuration. Verify the signature, expected issuer, intended audience and expiration before accepting the token.

## Bind the authorization exchange

PKCE lets a client prove that it started an authorization exchange. The client keeps a verifier and sends its derived challenge when authorization starts. The server checks the proof before giving the client tokens.

## Rotate refresh sessions

Refresh rotation replaces the current token after use. If a retired token appears again, the service revokes the token family and asks the user to sign in again.

## Verify your checks

Run the local tests for an expired token, an unexpected audience, a proof mismatch and reuse of a retired synthetic refresh token. Use a maintained library for production JWT validation.

## Practice

Run the tests and explain which decisions happen before the service trusts a token or continues a session.

Run python -m unittest discover -v from this folder.

## Official References

- <https://www.rfc-editor.org/rfc/rfc8725.html>
- <https://www.rfc-editor.org/rfc/rfc7636.html>

## Source Code Walkthrough (`jwt_pkce_lab.py`)
```python
"""Zero-dependency HS256 JWT verifier, OAuth2 PKCE S256 challenge lab, and refresh-token reuse detector."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import time


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(text: str) -> bytes:
    pad = "=" * ((4 - len(text) % 4) % 4)
    return base64.urlsafe_b64decode(text + pad)


def sign_jwt(payload: dict[str, object], secret: bytes, ttl_sec: int = 300, now: int | None = None) -> str:
    issued_at = int(time.time()) if now is None else now
    body = {**payload, "iat": issued_at, "exp": issued_at + ttl_sec}
    header_b64 = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    payload_b64 = _b64url_encode(json.dumps(body, separators=(",", ":")).encode())
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    sig = hmac.new(secret, signing_input, hashlib.sha256).digest()
    return f"{header_b64}.{payload_b64}.{_b64url_encode(sig)}"


def verify_jwt(
    token: str,
    secret: bytes,
    expected_aud: str,
    expected_iss: str,
    now: int | None = None,
) -> dict[str, object]:
    """Strictly enforce pinned HS256 algorithm, HMAC signature, expiration, audience, and issuer."""
    parts = token.split(".")
    if len(parts) != 3:
        raise ValueError("Malformed JWT structure")
    header_b64, payload_b64, sig_b64 = parts
    header = json.loads(_b64url_decode(header_b64))
    if header.get("alg") != "HS256":
        raise PermissionError(f"Rejected untrusted JWT alg={header.get('alg')!r}")
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    expected_sig = _b64url_encode(hmac.new(secret, signing_input, hashlib.sha256).digest())
    if not hmac.compare_digest(expected_sig, sig_b64):
        raise PermissionError("Invalid JWT signature")

    claims = json.loads(_b64url_decode(payload_b64))
    check_time = int(time.time()) if now is None else now
    if int(claims.get("exp", 0)) <= check_time:
        raise PermissionError("Expired JWT")
    if claims.get("aud") != expected_aud or claims.get("iss") != expected_iss:
        raise PermissionError("JWT aud/iss claim mismatch")
    return claims


def generate_pkce_pair() -> tuple[str, str]:
    verifier = _b64url_encode(secrets.token_bytes(32))
    challenge = _b64url_encode(hashlib.sha256(verifier.encode("ascii")).digest())
    return verifier, challenge


def verify_pkce(verifier: str, expected_challenge: str) -> bool:
    derived = _b64url_encode(hashlib.sha256(verifier.encode("ascii")).digest())
    return hmac.compare_digest(derived, expected_challenge)


class RefreshTokenFamilyStore:
    """Detect stolen refresh-token replay and revoke the entire session family immediately."""

    def __init__(self) -> None:
        self._families: dict[str, dict[str, object]] = {}

    def issue_session(self, family_id: str, user_id: str) -> str:
        tok = secrets.token_urlsafe(24)
        self._families[family_id] = {"user_id": user_id, "active_token": tok, "used": set(), "revoked": False}
        return tok

    def rotate(self, family_id: str, presented_token: str) -> str:
        fam = self._families[family_id]
        if fam["revoked"]:
            raise PermissionError("Token family already revoked")
        if presented_token in fam["used"]:
            fam["revoked"] = True
            raise PermissionError("Refresh token replay detected! Entire session family revoked.")
        if not hmac.compare_digest(str(fam["active_token"]), presented_token):
            raise PermissionError("Unknown refresh token")
        fam["used"].add(presented_token)
        next_tok = secrets.token_urlsafe(24)
        fam["active_token"] = next_tok
        return next_tok


if __name__ == "__main__":
    key = b"demo-hs256-signing-key-32-bytes!"
    tok = sign_jwt({"sub": "u-42", "aud": "api.demo", "iss": "auth.demo"}, key, ttl_sec=120, now=1000)
    print("Verified JWT claims:", verify_jwt(tok, key, "api.demo", "auth.demo", now=1010))
    ver, ch = generate_pkce_pair()
    print("PKCE S256 match:", verify_pkce(ver, ch))
```

**Line-by-Line Explanation:**
- **Line 12 (`_b64url_encode`):** Defines the core reusable function for this practical lab.
- **Line 13 (`return base64.urlsafe_b64encode(data).rstrip(b"=`):** Returns the verified result so both callers and automated tests can check it.
- **Line 16 (`_b64url_decode`):** Defines the core reusable function for this practical lab.
- **Line 17 (`pad`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`return base64.urlsafe_b64decode(text + pad)`):** Returns the verified result so both callers and automated tests can check it.
- **Line 21 (`sign_jwt`):** Defines the core reusable function for this practical lab.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Cybersecurity & OWASP (Token Security: Verify JWTs, Bind OAuth Exchanges and Rotate Sessions) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Cybersecurity & OWASP, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Cybersecurity & OWASP implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
