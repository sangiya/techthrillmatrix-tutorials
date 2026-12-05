"""Dockerfile best-practice auditor comparing bloated single-stage vs hardened multi-stage builds."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AuditResult:
    is_multi_stage: bool
    has_non_root_user: bool
    copies_manifest_before_src: bool
    issues: list[str]


def audit_dockerfile(content: str) -> AuditResult:
    lines = [ln.strip() for ln in content.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    from_count = sum(1 for ln in lines if ln.upper().startswith("FROM "))
    has_user = any(ln.upper().startswith("USER ") and "ROOT" not in ln.upper().split()[1] for ln in lines)

    manifest_idx = next((i for i, ln in enumerate(lines) if "COPY" in ln.upper() and ("REQUIREMENTS" in ln.upper() or "PACKAGE" in ln.upper())), None)
    copy_all_idx = next((i for i, ln in enumerate(lines) if ln.upper() in {"COPY . .", "COPY . /APP"}), None)
    copies_manifest_first = manifest_idx is not None and (copy_all_idx is None or manifest_idx < copy_all_idx)

    issues: list[str] = []
    if from_count < 2:
        issues.append("Single-stage build ships compiler/build tools inside final image.")
    if not has_user:
        issues.append("Missing non-root USER instruction (runs container as root).")
    if not copies_manifest_first:
        issues.append("COPY . . appears before dependency manifest, busting Docker layer cache on every code edit.")
    return AuditResult(from_count >= 2, has_user, copies_manifest_first, issues)


BLOATED_DOCKERFILE = """FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn
CMD ["uvicorn", "app:app"]
"""

OPTIMIZED_DOCKERFILE = """FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY app.py .
RUN useradd -r appuser
USER appuser
CMD ["uvicorn", "app:app"]
"""

if __name__ == "__main__":
    print("BLOATED:", audit_dockerfile(BLOATED_DOCKERFILE))
    print("OPTIMIZED:", audit_dockerfile(OPTIMIZED_DOCKERFILE))
