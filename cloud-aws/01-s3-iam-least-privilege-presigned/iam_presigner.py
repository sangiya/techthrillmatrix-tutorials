"""AWS S3 & IAM Least-Privilege Policy Evaluator + SigV4-style Presigner.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass
import fnmatch
import hashlib
import hmac
from urllib.parse import urlencode


@dataclass(frozen=True)
class Statement:
    effect: str  # "Allow" or "Deny"
    actions: tuple[str, ...]
    resources: tuple[str, ...]
    required_prefix: str | None = None


@dataclass(frozen=True)
class EvalResult:
    decision: str  # "ALLOW", "EXPLICIT_DENY", or "IMPLICIT_DENY"
    matched_statement: str | None


def evaluate_iam(
    statements: list[Statement],
    action: str,
    resource_arn: str,
    prefix: str | None = None,
) -> EvalResult:
    """Evaluate IAM policies with AWS semantics: Explicit Deny > Allow > Implicit Deny."""
    allowed_by: str | None = None
    for idx, stmt in enumerate(statements):
        action_hit = any(fnmatch.fnmatch(action, pat) for pat in stmt.actions)
        res_hit = any(fnmatch.fnmatch(resource_arn, pat) for pat in stmt.resources)
        cond_hit = stmt.required_prefix is None or (
            prefix is not None and prefix.startswith(stmt.required_prefix)
        )
        if not (action_hit and res_hit and cond_hit):
            continue
        label = f"stmt[{idx}]:{stmt.effect}:{','.join(stmt.actions)}"
        if stmt.effect == "Deny":
            return EvalResult("EXPLICIT_DENY", label)
        if stmt.effect == "Allow" and allowed_by is None:
            allowed_by = label

    if allowed_by is not None:
        return EvalResult("ALLOW", allowed_by)
    return EvalResult("IMPLICIT_DENY", None)


class PresignedUrlSigner:
    """Deterministic SigV4-inspired presigned URL signer & verifier."""

    def __init__(self, secret_key: bytes, region: str = "us-east-1", max_ttl: int = 900) -> None:
        self._secret = secret_key
        self._region = region
        self._max_ttl = max_ttl

    def _derive_signing_key(self, date_stamp: str) -> bytes:
        k_date = hmac.new(b"AWS4" + self._secret, date_stamp.encode(), hashlib.sha256).digest()
        k_region = hmac.new(k_date, self._region.encode(), hashlib.sha256).digest()
        k_service = hmac.new(k_region, b"s3", hashlib.sha256).digest()
        return hmac.new(k_service, b"aws4_request", hashlib.sha256).digest()

    def sign_put(
        self,
        bucket: str,
        key: str,
        content_type: str,
        max_bytes: int,
        issued_at: int,
        ttl: int = 300,
    ) -> dict[str, str]:
        if ttl <= 0 or ttl > self._max_ttl:
            raise ValueError(f"TTL {ttl}s must be within 1..{self._max_ttl}s")
        expires = issued_at + ttl
        canonical = f"PUT|{bucket}|{key}|{content_type}|{max_bytes}|{expires}"
        sig_key = self._derive_signing_key("20261207")
        signature = hmac.new(sig_key, canonical.encode(), hashlib.sha256).hexdigest()
        params = urlencode(
            {
                "X-Amz-Algorithm": "AWS4-HMAC-SHA256",
                "X-Amz-Expires": str(expires),
                "X-Amz-Content-Type": content_type,
                "X-Amz-Max-Bytes": str(max_bytes),
                "X-Amz-Signature": signature,
            }
        )
        return {
            "url": f"https://{bucket}.s3.{self._region}.amazonaws.com/{key}?{params}",
            "expires": str(expires),
            "signature": signature,
        }

    def verify_put(
        self,
        bucket: str,
        key: str,
        content_type: str,
        content_length: int,
        expires: int,
        max_bytes: int,
        signature: str,
        now: int,
    ) -> tuple[bool, str]:
        if now > expires:
            return False, "expired_url"
        if content_length <= 0 or content_length > max_bytes:
            return False, "payload_too_large"
        canonical = f"PUT|{bucket}|{key}|{content_type}|{max_bytes}|{expires}"
        sig_key = self._derive_signing_key("20261207")
        expected = hmac.new(sig_key, canonical.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, signature):
            return False, "signature_mismatch"
        return True, "ok"


if __name__ == "__main__":
    policy = [
        Statement("Allow", ("s3:GetObject", "s3:PutObject"), ("arn:aws:s3:::media-vault/uploads/*",), "tenant-42/"),
        Statement("Deny", ("s3:*",), ("arn:aws:s3:::media-vault/uploads/*.exe",)),
    ]
    print("valid_upload:", evaluate_iam(policy, "s3:PutObject", "arn:aws:s3:::media-vault/uploads/report.pdf", "tenant-42/invoices/"))
    print("blocked_exe:", evaluate_iam(policy, "s3:PutObject", "arn:aws:s3:::media-vault/uploads/payload.exe", "tenant-42/"))
    print("cross_tenant:", evaluate_iam(policy, "s3:GetObject", "arn:aws:s3:::media-vault/uploads/other.pdf", "tenant-99/"))
    signer = PresignedUrlSigner(b"demo-iam-role-session-secret")
    signed = signer.sign_put("media-vault", "uploads/tenant-42/doc.pdf", "application/pdf", 5_242_880, issued_at=1_700_000_000, ttl=180)
    print("verify_ok:", signer.verify_put("media-vault", "uploads/tenant-42/doc.pdf", "application/pdf", 102400, int(signed["expires"]), 5_242_880, signed["signature"], now=1_700_000_060))
    print("verify_tampered:", signer.verify_put("media-vault", "uploads/tenant-42/doc.pdf", "text/html", 102400, int(signed["expires"]), 5_242_880, signed["signature"], now=1_700_000_060))
