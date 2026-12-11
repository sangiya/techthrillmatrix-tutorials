"""Beginner-friendly Docker concepts & Dockerfile sanity helper for Lesson 1."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ContainerChecklist:
    has_base_from: bool
    has_start_cmd: bool
    exposes_port_mapping: bool
    ready: bool
    summary: str


def check_container_setup(dockerfile_text: str, run_command: str) -> ContainerChecklist:
    """Verify a starter Dockerfile has FROM + CMD/ENTRYPOINT and docker run exposes -p port."""
    lines = [
        ln.strip()
        for ln in (dockerfile_text or "").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    has_from = any(ln.upper().startswith("FROM ") for ln in lines)
    has_cmd = any(ln.upper().startswith(("CMD ", "ENTRYPOINT ")) for ln in lines)
    has_port = " -p " in f" {run_command} " or " --publish " in f" {run_command} "
    ready = has_from and has_cmd and has_port

    missing = []
    if not has_from:
        missing.append("FROM base line")
    if not has_cmd:
        missing.append("CMD start line")
    if not has_port:
        missing.append("-p port mapping on docker run")

    summary = (
        "Ready to package and share cleanly!"
        if ready
        else "Needs: " + ", ".join(missing)
    )
    return ContainerChecklist(
        has_base_from=has_from,
        has_start_cmd=has_cmd,
        exposes_port_mapping=has_port,
        ready=ready,
        summary=summary,
    )
