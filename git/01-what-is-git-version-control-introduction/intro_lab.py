"""Create and inspect a first Git commit in an isolated practice directory."""

from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def first_checkpoint(directory: Path) -> tuple[str, str]:
    """Return the staged changes and commit subject from a fresh practice folder."""
    if any(directory.iterdir()):
        raise ValueError("Choose an empty practice folder.")

    def git(*args: str) -> str:
        result = subprocess.run(
            ["git", *args], cwd=directory, check=True, capture_output=True, text=True
        )
        return result.stdout.strip()

    git("init")
    (directory / "report.txt").write_text("My first report.\n", encoding="utf-8")
    git("add", "report.txt")
    staged_items = git("diff", "--cached", "--name-status")
    git(
        "-c", "user.name=Course Demo", "-c", "user.email=demo@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-m", "Save first draft",
    )
    return staged_items, git("log", "-1", "--format=%s")


if __name__ == "__main__":
    with TemporaryDirectory() as practice:
        staged, checkpoint = first_checkpoint(Path(practice))
        print(f"Staged: {staged}")
        print(f"Saved: {checkpoint}")
