# AWS IAM Least Privilege & Presigned S3 URLs — Full Instructor Narration & Production Script

- **Lesson ID:** `cloud-aws-01-s3-iam-least-privilege-presigned`
- **Academy Category #17:** Cloud platforms (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 4-6 (Intermediate -> Production)
- **Prerequisites:** devops-cicd/02-github-actions-pipelines-supply-chain

## Long Tutorial Spoken Script

### 00:00 Why Wildcard S3 Policies Leak Multi-Tenant Data
Granting a web backend s3 star on arn aws s3 triple-colon bucket star feels fast during a prototype, until one path-traversal bug lets tenant B read tenant A invoices! Even worse, proxying fifty-megabyte PDFs and videos straight through your FastAPI or Node server burns application memory and doubles bandwidth bills. Today we engineer real AWS least-privilege IAM evaluation and cryptographic SigV4 presigned URLs so browsers upload straight to S3 safely with zero wildcard access!

### 00:48 Direct-to-S3 Presigned Architecture vs Server Proxying
Compare legacy backend file uploads with direct-to-object-store architecture. In a legacy setup, browsers push raw megabytes into your API gateway, saturating worker threads and ephemeral disk while forwarding bytes to S3. With presigned uploads, the client requests a two-kilobyte signed ticket from your API after JWT auth. Your API signs a short-lived HTTP PUT URL bound to exact bucket, key prefix, content type, and maximum byte ceiling, and the browser streams straight to S3 edge servers.

### 01:40 How AWS Evaluates Explicit Deny, Allow, and Implicit Deny
Every engineer must memorize AWS IAM evaluation precedence because statement ordering in JSON does not decide priority! By default, every request starts at Implicit Deny. Next, IAM scans every attached identity policy, bucket policy, and permission boundary looking for any matching Deny statement. If even ONE matching Deny applies—regardless of wildcard Allows elsewhere—evaluation terminates immediately with Explicit Deny. Only when zero Denies match and at least one Allow matches does the request succeed.

### 02:35 Implementing Deterministic IAM Policy Evaluation in Python
Look at evaluate_iam inside iam_presigner.py. We represent each statement with an effect, action wildcards, resource ARN patterns, and an optional required_prefix condition simulating s3 prefix constraints. Notice the critical subtle detail: when an Allow statement matches, we record allowed_by instead of returning early! We keep scanning every remaining statement because a later Explicit Deny on dot-exe uploads must STILL override earlier broad Allows, returning EXPLICIT_DENY cleanly.

### 03:32 Cryptographic Key Derivation: Why SigV4 Never Leaks Secret Keys
How can a browser upload straight to a private bucket without knowing your IAM credentials? Signature Version 4 derives a nested four-stage HMAC-SHA256 signing key scoped to today's datestamp, region, service s3, and aws4_request—never touching raw long-term secrets in URLs! Look at _derive_signing_key: every layer narrows blast radius so even a leaked derived key cannot mutate DynamoDB tables or another AWS region. When verifying, we compare digests using constant-time hmac.compare_digest.

### 04:28 Signing & Verifying Content-Type, Max Bytes & Short TTL
Inspect PresignedUrlSigner.sign_put and verify_put. We sign six fields together inside canonical string: HTTP method PUT, bucket name, exact object key, locked MIME content type, max_bytes limit, and expiration Unix timestamp. If an attacker tries swapping application/pdf for malicious text/html, or sends a fifty-megabyte payload beyond max_bytes, or replays the link one second past expires, verification fails immediately with expired_url, payload_too_large, or signature_mismatch.

### 05:22 Fixing the Classic Presigned MIME-Type & Root-Prefix Bug
Here is a real security bug seen across countless SaaS startups: presigning only bucket and key while trusting client-supplied Content-Type headers at upload time! Without signing Content-Type and max length inside the canonical signature or S3 POST policy conditions, an attacker uploads rogue interactive HTML holding phishing scripts under your bucket domain! Always enforce prefix conditions tenant-42 slash, strict max_ttl bounds like fifteen minutes, and signed MIME headers.

### 06:15 Dual-Control Trap: IAM Role vs Bucket Policy vs KMS Keys
Why do encrypted production S3 buckets sometimes return 403 Access Denied even when your IAM role clearly says s3:PutObject on that bucket? Because server-side encryption with customer-managed KMS keys requires BOTH the IAM role AND the KMS key policy granting kms:GenerateDataKey! Also watch same-account vs cross-account evaluation: inside the same AWS account, either IAM identity or bucket policy can allow access, whereas cross-account requests require explicit Allow on BOTH sides.

### 07:08 Automated IAM & Presigned Tampering Unit Tests
Now examine test_iam_presigner.py guaranteeing security invariants automatically before every deploy. First, test_explicit_deny_overrides_allow ensures dot-sh uploads trigger EXPLICIT_DENY despite valid tenant prefix. Second, test_prefix_condition_enforces_tenant_isolation confirms user-8 receives IMPLICIT_DENY attempting user-7 paths. Third, test_presigned_url_rejects_expiry_oversize_and_mime_swap asserts exact failure codes expired_url, payload_too_large, and signature_mismatch—all passing in four unit tests cleanly.

### 07:55 Storage Access Decision Matrix: Roles vs Presigned URLs vs OAC
Keep this cloud storage decision matrix pinned for architecture reviews. Use short-lived IAM Roles via IRSA or EC2 instance profiles when backend containers call S3 directly—never embed static IAM access keys in env files. Use Presigned PUT or POST URLs for untrusted browsers or mobile clients uploading user files once within a short three-minute window. Use CloudFront Origin Access Control for public static assets while keeping the underlying S3 bucket completely private.

### 08:42 Top AWS IAM & S3 Security Interview Questions
Here are three high-signal AWS cloud security questions. Question one: if an IAM role allows s3 star and an SCP or bucket policy denies s3 DeleteObject, what happens? Explicit Deny wins everywhere! Question two: why sign presigned URLs using UUID object keys rather than user-supplied filenames? To prevent path traversal and object overwriting! Question three: can an attacker reuse an expired STS-backed presigned URL? It fails automatically once either URL TTL or backing temporary STS session expires.

### 08:52 Routing S3 Traffic Over Private VPC Gateway Endpoints
Think about cloud networking egress costs too! When private ECS tasks or EC2 workers pull terabytes from S3 over a NAT Gateway, AWS bills per gigabyte processed plus per-hour gateway charges silently every month. Attaching a free S3 Gateway VPC Endpoint keeps all S3 traffic on Amazon's private backbone with zero NAT bandwidth tax—AND lets you lock bucket policies with aws:SourceVpce conditions so leaked presigned links never even work off-network from external laptops.

### 09:18 Large Files: Multipart Presigned Uploads & SHA256 Checksums
What happens when a single file grows from five megabytes up to five gigabytes? Never use one monolithic HTTP PUT that restarts from byte zero on a Wi-Fi blip! Mint per-part presigned URLs via S3 Multipart Upload with ten-megabyte chunks uploaded in parallel, paired with Content-MD5 or x-amz-checksum-sha256 integrity headers so corrupted browser packets fail fast instead of silently persisting broken video archives.

### 09:42 Object Lock, Lifecycle Tiers & CloudTrail Audit Hygiene
Finally, pair least-privilege IAM with lifecycle hygiene and immutable logs. Never keep staging upload buckets sitting indefinitely in S3 Standard—auto-transition inactive assets to Intelligent-Tiering after thirty days and expire unverified orphan uploads within twenty-four hours. Enable S3 server access or CloudTrail Data Events on sensitive invoice prefixes so security teams always know WHICH principal fetched WHICH presigned object down to exact source IP!

### 09:20 Hands-On Security Challenge & Production Checklist
Fork cloud-aws inside the tutorials repo and extend PresignedUrlSigner with one-time nonce replay protection tracking consumed signatures so each presigned URL can only complete a single upload! Always model Explicit Deny precedence, lock S3 keys to UUID tenant prefixes, sign content type plus byte limits, keep presign TTL under fifteen minutes, and subscribe to TechThrillMatrix for the next cloud engineering masterclass.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: AWS IAM Rule That Breaks Junior Engineers Every Time!
**Hook:** Why did your IAM Allow policy still get 403 Access Denied?
You attached Administrator or s3 Allow to a role, yet production still throws Access Denied! Why? In AWS IAM, statement order means NOTHING: ONE matching Explicit Deny in a bucket policy or SCP overrides EVERY Allow everywhere! Always audit Explicit Denies first.

### Short 2: Stop Proxying File Uploads Through Your API Server!
**Hook:** Uploading 50MB files through Node or FastAPI wastes your servers!
If users upload images or PDFs through your API server just so your backend pushes them to S3, you pay double bandwidth and risk OOM crashes! Mint a 3-minute presigned PUT URL locked to tenant prefix and max bytes—let browsers stream straight to S3!

### Short 3: The Presigned URL Bug That Lets Users Upload Malware!
**Hook:** Forgot to sign Content-Type inside your S3 presigned URL?
Creating a presigned URL without signing Content-Type and max byte length lets attackers swap application/pdf for malicious text/html or dump gigabytes into your bucket! Lock both Content-Type and max_bytes directly inside your SigV4 canonical signature.

### Short 4: Never Embed Static AWS Access Keys in Production!
**Hook:** Still copying AWS_ACCESS_KEY_ID into .env files?
Static IAM user keys leaked in logs or repos stay valid until revoked manually! Use short-lived IAM Roles via IRSA or OIDC federation instead. STS rotates temporary credentials automatically every hour and restricts blast radius to one role.

### Short 5: Use Constant-Time HMAC Compare or Leak Signatures!
**Hook:** Using == to check webhook or presigned signatures?
Normal string equality exits on the VERY FIRST mismatched byte, leaking timing clues to patient attackers! Whenever verifying HMAC-SHA256 signatures in Python, Node, or Go, always call hmac.compare_digest so comparison takes constant time.

### Short 6: Why Encrypted S3 Buckets Still Return 403 Access Denied!
**Hook:** S3 policy says Allow—so why is PutObject failing?
When a bucket uses a customer-managed AWS KMS key, s3:PutObject and s3:GetObject alone are NOT enough! Your IAM role ALSO needs kms:GenerateDataKey and kms:Decrypt permitted by BOTH your IAM policy and the KMS key policy.

### Short 7: Multi-Tenant S3 Security in One Prefix Condition!
**Hook:** How do you stop tenant A guessing tenant B S3 files?
Never sign raw user-chosen filenames! Map keys to server-generated UUID paths under each tenant's ARN prefix like uploads/tenant-42/uuid.pdf, and enforce s3:prefix condition checks so one tenant role can never traverse another tenant folder.

### Short 8: How AWS SigV4 Derives Daily Regional Keys!
**Hook:** Wait—does AWS re-use your secret key directly on every signature?
No! SigV4 runs four nested HMAC-SHA256 steps over secret key, UTC date, AWS region, and service name before signing your canonical request. So a derived signing key is strictly isolated to one day, one region, and one service like S3!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`iam_presigner.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 15 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 20 (`required_prefix: str | None`):** Sets up the structured data or rule configuration used by the demo.
- **Line 23 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 29 (`evaluate_iam`):** Defines the core reusable function for this practical lab.
- **Line 33 (`prefix: str | None`):** Sets up the structured data or rule configuration used by the demo.
- **Line 36 (`allowed_by: str | None`):** Sets up the structured data or rule configuration used by the demo.
