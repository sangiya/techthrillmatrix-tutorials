# Docker Multi-Stage Builds, Layer Caching & Non-Root Security — Full Instructor Narration & Production Script

- **Lesson ID:** `docker-01-multi-stage-dockerfiles`
- **Academy Category #19:** Containers and orchestration (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 2-4 (Beginner -> Intermediate)
- **Prerequisites:** linux-shell/02-processes-signals-pipes-debugging

## Long Tutorial Spoken Script

### 00:00 Why Naive Dockerfiles Ship 1GB Images & Slow CI
Picture editing one single line inside a tiny Python or Node file, pushing to GitHub, and waiting six minutes while Docker re-downloads every single dependency—shipping a bloated one-gigabyte root-privileged container holding full compilers in production! Every backend team hits those exact three pain points: busted layer caching, compiler bloat inside final images, and containers running as root. Today we fix all three cleanly using multi-stage builds, optimal layer ordering, non-root users, and automated Python Dockerfile auditing.

### 00:55 How Docker Image Layers & Cache Invalidation Work
Think of a Dockerfile like stacked transparent sheets stacked strictly top to bottom. Each instruction—FROM, WORKDIR, COPY, RUN—adds an immutable cacheable layer. Here is the golden rule of container speed: the instant ANY layer changes—even one space inside app.py—Docker invalidates THAT layer AND every single line written underneath it! Placing fast-changing app code BEFORE slow package installs forces Docker to re-install gigabytes of libraries on every single commit.

### 01:55 Anatomy of a Broken Single-Stage Dockerfile
Inspect BLOATED_DOCKERFILE inside dockerfile_linter.py lines thirty-five through forty. Look how innocent those five lines appear at first glance: FROM python three eleven, WORKDIR app, COPY dot dot, RUN pip install fastapi uvicorn, CMD uvicorn! Yet running our auditor catches three serious production flaws instantly: one, single-stage ships heavy compilers and apt toolchains; two, COPY dot dot sits BEFORE pip install so changing any source file invalidates the package cache; three, no USER instruction exists so the app runs as root.

### 02:55 How Multi-Stage Builds Slash Image Weight
How do you compile C extensions, TypeScript, or Python wheels during build time without shipping GCC compilers or npm cache inside production? Multi-stage builds! You declare a temporary builder stage named FROM base AS builder to compile packages cleanly into a target folder. Next you write a fresh second FROM statement—wiping all heavy build artifacts clean—and copy ONLY your compiled packages and application code from dash dash from equals builder into a slim runtime container.

### 03:55 Walking Through Our Hardened Multi-Stage Dockerfile
Look line by line at OPTIMIZED_DOCKERFILE inside dockerfile_linter.py lines forty-two through fifty-four. Stage one starts FROM python three eleven slim AS builder, copies ONLY requirements.txt first, and installs packages with dash dash no-cache-dir into slash install! Stage two starts fresh FROM slim, pulls only compiled files via COPY dash dash from equals builder, copies app.py cleanly at the end, creates a dedicated non-root userapp via useradd, switches USER appuser, and launches uvicorn safely.

### 04:50 The Missing File That Leaks Secrets: .dockerignore
Even with a multi-stage Dockerfile, one overlooked file triggers huge security and speed disasters: omitting dot dockerignore! Without dot dockerignore, running docker build sends your entire dot git history, local virtual environments, node_modules, temporary renders, and secret dot env files directly into the Docker build context daemon—slowing transfers and risking accidentally baking private API keys right into intermediate layers! Add dot git, dot venv, secrets, and pycache to dot dockerignore on day one.

### 05:45 Why Running Containers as Root Is Dangerous
Think container isolation automatically blocks root attacks? Not completely! If your API has a library vulnerability allowing remote command execution and your Dockerfile omitted USER, that attacker executes inside the container with UID zero root privileges—capable of overwriting system binaries, probing mounted sockets, or escalating across kernel bugs! Adding useradd plus USER appuser cuts privilege blast radius immediately and passes Kubernetes Pod Security restricted checks out of the box.

### 06:35 Building an Automated Dockerfile Policy Auditor
In real platform teams, policy shouldn't rely solely on manual PR nagging! Examine audit_dockerfile inside dockerfile_linter.py lines fifteen through thirty-two. It parses non-comment lines cleanly, verifies at least two FROM stages exist, verifies a non-root USER line exists, and compares line index positions checking whether COPY requirements precedes COPY dot dot. Any violation returns structured issues strings immediately inside CI before building slow images.

### 07:25 Choosing Base Images: Distroless vs Slim vs Alpine
Should every Python or Java image blindly pick Alpine just to chase five extra megabytes? Watch out! Python wheels compiled against standard glibc often fall back to slow from-source compilation on musl-based Alpine images—making builds ten minutes slower and crashing native binaries! For Python, Debian slim hits the sweet spot of small size plus prebuilt wheels; for compiled Go or Java jars, Distroless or slim LTS wins cleanly without unnecessary shells.

### 08:00 Layer Commit Trap: Never Delete Files in a Separate RUN Step
Here is a subtle image bloat trap catching even mid-level DevOps engineers: deleting temporary installers in a LATER RUN line does NOT shrink your final Docker image! Why? Because Docker image layers are immutable snapshots stacked sequentially. Any tarball or apt cache committed inside RUN line one stays preserved permanently inside layer one's history—deleting it on RUN line two merely hides it in a whiteout file! Chain apt-get update, package install, and rm cleanup inside the exact same single RUN instruction separated by ampersands.

### 08:45 Exec-Form CMD, PID 1 Signals & Graceful Shutdowns
Look closely at the final line of OPTIMIZED_DOCKERFILE: CMD square bracket uvicorn, app:app—known as JSON exec form rather than bare shell string CMD uvicorn! Why does bracket notation matter in Kubernetes and ECS production clusters? Shell form wraps your app inside sh -c as PID 1, which often swallows SIGTERM graceful shutdown signals—leaving containers killed forcefully after thirty seconds with dropped requests! Exec form launches your server directly as PID 1 so graceful draining finishes in milliseconds cleanly.

### 09:30 Top Docker & Container Interview Questions
Let's wrap up with three common Docker interview checks. First: what is the practical difference between COPY and ADD? Always prefer COPY—ADD auto-extracts archives and fetches remote URLs unpredictably. Second: why pin major-minor tags like python three eleven slim instead of latest? Because latest mutates over time and silently breaks reproducible builds months later. Third: what reduces image CVE alerts fastest? Combining multi-stage slim or distroless runtimes with pinned base digests and regular dependency rebuilds!

### 10:10 Speeding Up GitHub Actions With Docker Buildx GHA Caching
One final tip before wrapping up: optimizing Dockerfile COPY order helps locally right away, yet fresh cloud CI runners start from blank disks on every pull request unless you wire Buildx remote caching! Enabling cache-from type equals gha alongside multi-stage slim builds persists your dependency builder stage safely inside GitHub Actions cache—letting pull-request builds download only changed app layers in fifteen seconds instead of recompiling Python wheels from zero on every push.

### 08:20 Practice Challenge & Container Checklist
Extend dockerfile_linter.py right now as your practical challenge: add a rule checking that Python pip install commands pass dash dash no-cache-dir, and add a new assertion covering it inside test_dockerfile_linter.py. Ship small containers with multi-stage builds, place dependency manifests before COPY dot dot, exclude secrets with dot dockerignore, and always switch away from root via USER.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why Every Code Edit Re-Downloads Your Docker Packages!
**Hook:** Swap 2 lines in your Dockerfile and save 5 minutes per build!
Edit one tiny line of app code and watch Docker reinstall every Python or npm package all over again? You wrote COPY dot dot BEFORE pip install! Docker caches top to bottom—the moment COPY dot dot changes, every line below invalidates. Copy requirements.txt first, install dependencies, then COPY source code at the end!

### Short 2: Docker Multi-Stage Builds Explained in 35 Seconds
**Hook:** Stop shipping 1GB compilers inside production containers!
Why deploy a 1-gigabyte container when your app only needs 80 megabytes? Use multi-stage builds! Stage one uses FROM slim AS builder to install wheels and build bundles. Stage two starts fresh, runs COPY dash dash from equals builder to grab only compiled artifacts, and drops build tools completely!

### Short 3: Stop Running Docker Containers as Root (Security Fix)
**Hook:** By default, Docker runs your app as UID 0 root!
Did you know containers run as root by default unless you change it? If an API flaw allows command execution, root privileges inside the container maximize damage. Fix it in two lines before CMD: RUN useradd dash r appuser, then USER appuser. Zero downside, huge security upgrade!

### Short 4: The Forgotten File That Leaks .env Secrets Into Docker
**Hook:** Think Docker ignores .git and .env automatically? WRONG!
Think Docker skips your dot git history and dot env secrets automatically when building? Never! COPY dot dot ships everything unless listed inside dot dockerignore! Always add dot git, dot env, dot venv, and node_modules to dot dockerignore on day one!

### Short 5: Alpine vs Debian Slim for Python Dockerfiles (Don't Trap Yourself)
**Hook:** Why Alpine Linux makes Python Docker builds 10x SLOWER!
Everyone tells beginners to use Python Alpine for small images—until pip tries compiling pandas or cryptography from C source because Alpine uses musl instead of standard glibc! For Python, choose Debian slim for prebuilt wheels; save Alpine for Go and static web servers!

### Short 6: Save 200MB in 1 Flag: pip --no-cache-dir Inside Docker
**Hook:** Leaving pip's download cache inside containers wastes huge space!
Every time pip install runs inside a container without flags, it leaves gigabytes or hundreds of megabytes of downloaded wheel archives sitting cached inside your image layer forever! Add dash dash no-cache-dir to every RUN pip install command—zero app impact, instant smaller image!

### Short 7: Why Separate RUN Layers Cost More Space Than Combining
**Hook:** Deleting files in a later RUN step does NOT shrink your image!
Classic Docker trap: creating a huge installer archive in RUN step one, then deleting it in RUN step two! Because Docker layers are immutable snapshots, layer one STILL holds those deleted bytes forever! Download, extract, and rm cleanup inside the SAME single RUN command!

### Short 8: How to Unit Test Dockerfiles in CI Without Building Images
**Hook:** Audit every Dockerfile in 1 millisecond before docker build!
Tired of reviewing pull requests only to catch single-stage builds, missing non-root users, and bad COPY order? Write a tiny Python linter checking FROM counts, USER lines, and manifest ordering in zero point zero milliseconds inside CI!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`dockerfile_linter.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 7 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 15 (`audit_dockerfile`):** Defines the core reusable function for this practical lab.
- **Line 16 (`lines`):** Sets up the structured data or rule configuration used by the demo.
- **Line 17 (`from_count`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`has_user`):** Sets up the structured data or rule configuration used by the demo.
- **Line 20 (`manifest_idx`):** Sets up the structured data or rule configuration used by the demo.
