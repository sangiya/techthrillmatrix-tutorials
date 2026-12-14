"""Real automated Git lab comparing merge vs rebase and reflog recovery in a temporary repo."""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


def run_git(repo: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def simulate_merge_rebase_and_reflog() -> dict[str, str]:
    with tempfile.TemporaryDirectory(prefix="ttm_git_lab_") as tmp:
        repo = Path(tmp) / "demo"
        repo.mkdir()
        run_git(repo, "init", "-b", "main")
        run_git(repo, "config", "user.name", "TechThrillMatrix")
        run_git(repo, "config", "user.email", "tutorials@techthrillmatrix.example")

        (repo / "app.txt").write_text("v1\n", encoding="utf-8")
        run_git(repo, "add", "app.txt")
        run_git(repo, "commit", "-m", "init main")

        run_git(repo, "checkout", "-b", "feat/login")
        (repo / "login.txt").write_text("login ready\n", encoding="utf-8")
        run_git(repo, "add", "login.txt")
        run_git(repo, "commit", "-m", "add login")

        run_git(repo, "checkout", "main")
        (repo / "hotfix.txt").write_text("hotfix\n", encoding="utf-8")
        run_git(repo, "add", "hotfix.txt")
        run_git(repo, "commit", "-m", "hotfix on main")

        run_git(repo, "checkout", "feat/login")
        run_git(repo, "rebase", "main")
        linear_log = run_git(repo, "log", "--oneline")

        bad_before_reset = run_git(repo, "rev-parse", "HEAD")
        run_git(repo, "reset", "--hard", "HEAD~1")
        recovered_sha = run_git(repo, "reflog", "-n", "2", "--format=%H").splitlines()[1]
        run_git(repo, "reset", "--hard", recovered_sha)
        after_rescue_log = run_git(repo, "log", "--oneline")
        return {
            "linear_log": linear_log,
            "lost_commit": bad_before_reset,
            "recovered_commit": recovered_sha,
            "after_rescue_log": after_rescue_log,
        }


if __name__ == "__main__":
    out = simulate_merge_rebase_and_reflog()
    print("LINEAR REBASE LOG:\n" + out["linear_log"])
    print("REFLOG RESCUED:", out["lost_commit"] == out["recovered_commit"])
