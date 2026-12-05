# Docker #1: Multi-Stage Builds & Layer Caching

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Runtime:** Python 3.11+ & Docker Engine 24+

## Objectives
- Understand why single-stage Dockerfiles ship bloated compilers, root access, and broken build caches.
- Structure multi-stage builds (`FROM ... AS builder` -> clean runtime image) to slash container size.
- Order `COPY requirements.txt` before `COPY . .` to maximize Docker layer caching.
- Enforce non-root container execution (`USER appuser`) and verify with automated Python audits.

## Run & Verify
```bash
python dockerfile_linter.py
python -m unittest test_dockerfile_linter.py -v
```

## Verified Output
```text
BLOATED: AuditResult(is_multi_stage=False, has_non_root_user=False, copies_manifest_before_src=False, issues=[...])
OPTIMIZED: AuditResult(is_multi_stage=True, has_non_root_user=True, copies_manifest_before_src=True, issues=[])
Ran 2 tests in 0.000s - OK
```
