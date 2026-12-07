# Linux Processes, Signals (SIGTERM vs SIGKILL), Zombies & Pipes

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #3:** Operating systems and compilers | **YouTube Category:** Education (`27`)  
**Level:** Level 2-4 (Beginner -> Intermediate) | **Prerequisites:** [`git/01-rebase-vs-merge-conflict-recovery`](../../git/01-rebase-vs-merge-conflict-recovery/README.md)

## Learning Objectives
- Exit Codes 137 & 143, Waitpid Reaping, PID 1 Orphans & SIGPIPE

## Everyday Intuition (Level 0-2 Beginner Entry)
Seeing Kubernetes Pod Exit Code 137, orphaned child tasks, or zombies inside ps aux feels mysterious until you understand Linux process tables and POSIX signal mechanics! Sending SIGKILL nine tears a binary out of memory instantly—leaving corrupted unflushed buffers behind—while SIGTERM fifteen grants clean shutdown hooks, and un-reaped children become zombies forever! Today inside proc_pipe_lab.py, we model fork lifecycles, zombie waitpid reaping, orphan PID 1 reparenting, and streaming SIGPIPE stops.

## Internal Architecture & Flow (Level 3-4)
- **1. fork() Child Creation**: Child PID links back to parent ppid inside kernel table
- **2. Signal (128 + N)**: SIGTERM(15)=143 clean drain; SIGKILL(9)=137 hard cut; SIGPIPE(13)=141
- **3. ZOMBIE Slot Hold**: Holds exit code intact until parent invokes waitpid()
- **4. PID 1 Reparenting**: Orphaned running tasks re-attach to PID 1 / tini init
- **App Directly as PID 1**: Often ignores SIGTERM + leaks zombie children
- **tini / --init PID 1**: Forwards SIGTERM cleanly + reaps all zombies via waitpid
- **137 + OOMKilled Event**: Exceeded container memory limit -> profile heap / raise limit
- **137 After 30s Drain**: App ignored SIGTERM (15) until Kubernetes sent SIGKILL (9)
- **143 Clean Exit**: App handled SIGTERM within terminationGracePeriodSeconds
- **ps auxf**: Shows PPID trees & <defunct> Z zombies
- **ss -tulpn**: Lists listening TCP/UDP ports fast
- **lsof -p PID / /proc**: Finds leaked open files & sockets
- **Soft/Hard ulimit -n**: Default 1024 caps per-process socket + file descriptors
- **/proc/<pid>/fd Count**: Instant non-invasive live check for leaked sockets/pipes
- **Context Manager Close**: Always wrap files & HTTP pools in try-finally / with blocks
- **Page Cache vs Active RSS**: Reclaimable disk cache shouldn't trigger false alarms
- **Working Set -> OOM Threshold**: Alert at 85% working_set well before hard cgroup kill

## When to Use vs. When to Avoid (Trade-off Matrix)
| Signal (#) | Exit (128+N) | Production Meaning |
| --- | --- | --- |
| SIGTERM (15) | 143 | Graceful stop request—close sockets & flush disks |
| SIGKILL (9) | 137 | Hard uncatchable kill (OOMKilled or expired grace period) |
| SIGPIPE (13) | 141 | Downstream pipe closed early (e.g. yes | head -n 5) |

## Runnable Source Files & Verification Command
- **Source & Tests:** `proc_pipe_lab.py`, `test_proc_pipe_lab.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python proc_pipe_lab.py
sub_orphan_reparented_ppid: 1
worker_flushed_after_sigkill: False code: 137
zombies_before_waitpid: [101]
reaped_code: 137 zombies_after: []
```

## Common Mistakes & Production Fix
### Graceful SIGTERM Drain Before Uncatchable SIGKILL
**Problematic Pattern:**
```text
kill -9 $PID  # Exit 137; drops DB transactions & buffers mid-write!
```
**Production-Safe Pattern:**
```text
kill -TERM $PID  # Trap flushes logs, drains HTTP, then exits
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `proc_pipe_lab.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_proc_pipe_lab.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Linux Processes, Signals (SIGTERM vs SIGKILL), Zombies & Pipes fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Linux Processes, Signals (SIGTERM vs SIGKILL), Zombies & Pipes.

## Course Navigation
- **Prerequisites:** [`git/01-rebase-vs-merge-conflict-recovery`](../../git/01-rebase-vs-merge-conflict-recovery/README.md)
- **Next Lesson:** [`python/01-async-asyncio-concurrency`](../../python/01-async-asyncio-concurrency/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://man7.org/linux/man-pages/man7/signal.7.html
- https://www.gnu.org/software/bash/manual/
