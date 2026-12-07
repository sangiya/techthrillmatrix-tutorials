# AWS IAM Least Privilege & Presigned S3 URLs

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #17:** Cloud platforms | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 4-6 (Intermediate -> Production) | **Prerequisites:** [`devops-cicd/01-github-actions-pipelines-supply-chain`](../../devops-cicd/01-github-actions-pipelines-supply-chain/README.md)

## Learning Objectives
- Explicit Deny Rules, Tenant ARN Scoping & Direct Client Uploads

## Everyday Intuition (Level 0-2 Beginner Entry)
Granting a web backend s3 star on arn aws s3 triple-colon bucket star feels fast during a prototype, until one path-traversal bug lets tenant B read tenant A invoices! Even worse, proxying fifty-megabyte PDFs and videos straight through your FastAPI or Node server burns application memory and doubles bandwidth bills. Today we engineer real AWS least-privilege IAM evaluation and cryptographic SigV4 presigned URLs so browsers upload straight to S3 safely with zero wildcard access!

## Internal Architecture & Flow (Level 3-4)
- **1. Auth & Policy Check**: API validates JWT and checks tenant ARN prefix before signing
- **2. Bounded Presigned URL**: 180s TTL + exact Content-Type + max byte cap baked into HMAC
- **3. Direct Browser -> S3 PUT**: Heavy binary bytes bypass API servers completely
- **4. IAM Explicit Deny Guard**: Bucket policy blocks dangerous extensions like .exe globally
- **Start: Default Deny**: Everything starts forbidden (Implicit Deny)
- **Any Matching Deny?**: Immediate EXPLICIT_DENY—overrides all Allows
- **At Least 1 Allow?**: Checks action, resource ARN, and Condition
- **HMAC(AWS4+Secret, Date)**: Scopes key validity strictly to single UTC day
- **HMAC(kDate, Region -> S3)**: Locks key to us-east-1 and S3 service only
- **hmac.compare_digest()**: Constant-time signature check blocks timing leaks
- **Same-Account Request**: Identity Allow OR Bucket Allow (and zero Explicit Deny)
- **Cross-Account Request**: Requires Identity Allow AND Target Bucket Allow
- **SSE-KMS Encrypted Bucket**: Must ALSO allow kms:GenerateDataKey / kms:Decrypt
- **S3 Block Public Access**: Account-level safety net blocking accidental public ACLs
- **Public Route via NAT Gateway**: Pays per-GB NAT fee + routes over internet path
- **Free S3 Gateway Endpoint**: Private AWS backbone + free traffic + aws:SourceVpce lock
- **InitiateMultipart**: Backend validates quota + issues UploadId
- **Parallel 10MB Parts**: Each chunk gets its own 5-min presigned URL
- **SHA256 + Complete**: Verifies chunk checksums before assembling object

## When to Use vs. When to Avoid (Trade-off Matrix)
| Pattern | Best Use Case | Key Lifetime |
| --- | --- | --- |
| IAM Role (OIDC/IRSA) | Microservices reading/writing buckets | Auto-rotated STS tokens |
| Presigned PUT / POST | User file uploads directly from browser | 60s to 900s max TTL |
| CloudFront OAC | Private bucket behind global CDN cache | SigV4 signed edge origin |

## Runnable Source Files & Verification Command
- **Source & Tests:** `iam_presigner.py`, `test_iam_presigner.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python iam_presigner.py
valid_upload: EvalResult(decision='ALLOW', matched_statement='stmt[0]:Allow:s3:GetObject,s3:PutObject')
blocked_exe: EvalResult(decision='EXPLICIT_DENY', matched_statement='stmt[1]:Deny:s3:*')
cross_tenant: EvalResult(decision='IMPLICIT_DENY', matched_statement=None)
```

## Common Mistakes & Production Fix
### Bind MIME Type & Max Size Inside Presigned Policy
**Problematic Pattern:**
```text
sign(bucket=b, key=user_filename, expires=86400)
# Lets attackers store HTML/EXE payloads up to 5GB!
```
**Production-Safe Pattern:**
```text
sign_put(bucket, f'uploads/{tenant_id}/{uuid}.pdf',
  content_type='application/pdf', max_bytes=5_242_880, ttl=180)
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `iam_presigner.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_iam_presigner.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does AWS IAM Least Privilege & Presigned S3 URLs fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for AWS IAM Least Privilege & Presigned S3 URLs.

## Course Navigation
- **Prerequisites:** [`devops-cicd/01-github-actions-pipelines-supply-chain`](../../devops-cicd/01-github-actions-pipelines-supply-chain/README.md)
- **Next Lesson:** [`cybersecurity/01-api-security-owasp`](../../cybersecurity/01-api-security-owasp/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html
