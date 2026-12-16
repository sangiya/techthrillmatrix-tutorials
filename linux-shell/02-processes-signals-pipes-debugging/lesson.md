# Linux Processes, Signals (SIGTERM vs SIGKILL), Zombies & Pipes — Full Instructor Narration & Production Script

- **Lesson ID:** `linux-shell-01-processes-signals-pipes-debugging`
- **Academy Category #3:** Operating systems and compilers (YouTube Category: `Education` / `27`)
- **Level:** Level 2-4 (Beginner -> Intermediate)
- **Prerequisites:** git/02-rebase-vs-merge-conflict-recovery

## Long Tutorial Spoken Script

### 00:00 What Exit Codes 137, 143 & Zombie PIDs Actually Tell You
Seeing Kubernetes Pod Exit Code 137, orphaned child tasks, or zombies inside ps aux feels mysterious until you understand Linux process tables and POSIX signal mechanics! Sending SIGKILL nine tears a binary out of memory instantly—leaving corrupted unflushed buffers behind—while SIGTERM fifteen grants clean shutdown hooks, and un-reaped children become zombies forever! Today inside proc_pipe_lab.py, we model fork lifecycles, zombie waitpid reaping, orphan PID 1 reparenting, and streaming SIGPIPE stops.

### 00:48 Inside the Kernel Process Table, Signals & Exit Code 128+N
Walk through Unix process anatomy in four layers. When a supervisor calls fork, the child inherits open descriptors and points ppid at its parent. When a child terminates, Unix keeps its exit status sitting in the process table in state ZOMBIE—taking zero RAM pages, just a PID slot—until its parent reads waitpid to reap it. If a parent dies first, the kernel reparents orphan children cleanly to PID 1 or subreapers. Meanwhile signals encode exit status cleanly via 128 plus signal number!

### 01:42 SIGTERM (15) Graceful Flush vs SIGKILL (9) Kernel Termination
Never kill production databases or queues directly with kill dash nine as your first move! SIGTERM signal fifteen asks a process politely to trap the signal, finish in-flight HTTP requests, flush buffered writes to disk, and release sockets cleanly—exiting 143 (or 0 if caught). SIGKILL signal nine is uncatchable by user code: the kernel drops page tables immediately (exit 137), leaving dirty buffers unflushed and connections dangling!

### 02:38 Simulating fork, SIGKILL Orphans & waitpid Reaping in Python
Inspect KernelProcessTable inside proc_pipe_lab.py. Here we fork gunicorn-worker from init PID 1 with dirty buffered writes, then fork child ffmpeg-subtask beneath it. Sending SIGKILL signal nine immediately terminates the worker leaving flushed_buffers False and exit code 137—AND look what happens to ffmpeg-subtask: its parent vanished, so the kernel reparents it straight to PID 1! Finally, calling waitpid clears zombie slot 101 cleanly.

### 03:35 Why Docker Containers Need tini / --init as PID 1
Ever seen containers accumulate hundreds of defunct zombie child processes over weeks? Remember Linux grants PID 1 special rules: inside containers, whatever ENTRYPOINT binary starts first becomes PID 1—often a Node or bash script ignoring orphaned SIGCHLD signals cleanly! Unlike regular systemd, bash scripts running PID 1 also ignore SIGTERM unless explicitly trapped! Running tini or docker run dash-dash-init as PID 1 forwards SIGTERM properly AND reaps every orphaned zombie.

### 04:30 How Unix Pipelines Stop Early via SIGPIPE (Exit Code 141)
How can chaining cat giant_ten_gb_log pipe head dash n two finish in two milliseconds instead of reading ten gigabytes?! Because Unix pipes propagate backpressure via EOF and SIGPIPE! The instant head reads two lines and closes stdin, the kernel fires SIGPIPE signal thirteen (exit 141 = 128 + 13) back at the upstream producer writing to a closed pipe, halting wasted work cleanly!

### 05:25 Decoding Kubernetes Exit 137: Cgroup OOM-Kill vs Manual Kill
In real cloud production, 90% of unexpected Exit 137 crashes are NOT angry engineers typing kill dash nine—they are Linux kernel cgroup OOM-killer sweeps! When a container exceeds its memory limit, the kernel instantly sends uncatchable SIGKILL signal nine to the highest RSS consumer (exit 137). Distinguish planned shutdown timeouts from OOM kills immediately using kubectl describe pod looking for Reason equals OOMKilled plus dmesg kernel logs.

### 06:18 Proving Signal Flush, Orphan Reparenting & SIGPIPE Behavior
Inspect test_proc_pipe_lab.py verifying our kernel process invariants automatically. First, test_sigterm_flushes_whereas_sigkill_skips_flush_and_reaps_zombie validates exit codes 143 versus 137, dirty buffer safety, and zero remaining zombies post-waitpid. Second, test_orphan_reparents_to_pid_1 asserts killed parents pass orphans cleanly to PID 1. Third, test_sigpipe_halts_upstream_producer_early proves producer stops at item two with code 141 across all 3 tests!

### 07:05 Linux Signal & Pipe Ops Reference Matrix
Bookmark this Linux operations signal table for on-call triage. Signal 2 SIGINT triggers when pressing Ctrl-C interactively at a TTY. Signal 15 SIGTERM is Kubernetes and systemd's polite shutdown signal returning 143 unless trapped cleanly to zero. Signal 9 SIGKILL returns 137 uncatchably—for stuck hangs or OOM kills. Signal 13 SIGPIPE returns 141 whenever downstream closes pipes early—watch bash set -o pipefail before mixing head with strict CI scripts!

### 07:55 Top Linux Systems & SRE Interview Questions
Ace these classic Linux kernel systems questions cleanly. Question one: why can you NOT kill a Zombie process using kill dash nine? Because a zombie is ALREADY dead—it holds zero running CPU or memory; only its parent calling waitpid (or killing the broken parent so init PID 1 adopts and reaps it) removes the slot! Question two: what happens if every PID slot fills with zombies? fork fails with EAGAIN resource temporarily unavailable! Question three: shell-form vs exec-form Dockerfile CMD? Exec-form sends SIGTERM straight to your app instead of burying it inside sh.

### 08:42 Four Fast Linux Commands for Live Process & Socket Triage
Keep these four fast Linux inspection commands in muscle memory before restarting hung services. Run ps auxf to draw parent-child trees spotting defunct Z states and broken supervisors immediately. Run ss dash tulpn to view active sockets replacing legacy netstat. Inspect lsof dash p PID or /proc/PID/fd for leaked unclosed descriptors, and run strace carefully in staging to observe exact blocking syscalls.

### 08:52 File Descriptor Leaks, ulimit EMFILE & /proc Inspection
Watch what happens inside busy Linux API servers forgetting to close sockets or temporary log files cleanly: open entries accumulate quietly inside /proc/<pid>/fd until the kernel hits RLIMIT_NOFILE and EVERY incoming accept or database connect fails instantaneously with Too Many Open Files EMFILE! Spot leaks in seconds by counting ls /proc/<pid>/fd and inspecting socket states with ss without touching source code first.

### 09:18 Killing Child Subtrees Cleanly via Process Groups (PGID)
Here is a subtle shell scripting failure: timing out a bash build wrapper script by sending SIGTERM strictly to the parent PID while its compiled Go or FFmpeg child keeps chewing 100% CPU orphaned silently! Launch subprocesses inside a dedicated process group via setsid / os.setpgrp and signal negative PGID (kill -- -$PGID) so parents AND grandchildren terminate together cleanly!

### 09:42 Systemd MemoryHigh Throttling vs Sudden Container OOM Kills
Understand why Linux cgroups v2 distinguishes soft pressure limits cleanly before nuking processes! Setting Kubernetes memory requests equal to limits alongside Prometheus container_memory_working_set alerts gives engineering teams hours of runway to inspect heap profiles BEFORE cgroup hard limits pull the Exit 137 SIGKILL trigger across production replicas during midnight traffic peaks.

### 09:20 Hands-On Linux Lab Challenge & SRE Checklist
Extend proc_pipe_lab.py in the tutorials repo as your next hands-on challenge: add automatic child reaping onto PID 1 when orphans exit cleanly so systemd-init never accumulates defunct zombies, and add a new passing test proving empty zombie_pids after orphan termination! Trap SIGTERM cleanly, pair containers with tini, inspect Exit 137 for OOM events, and subscribe to TechThrillMatrix for more Linux and distributed systems deep dives.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why You CANNOT Kill a Linux Zombie Process With kill -9!
**Hook:** Running kill -9 on a Z zombie process and watching NOTHING happen?
You cannot kill a zombie with kill -9 because a zombie is ALREADY dead! It uses zero RAM—just one PID slot holding its exit code until its parent calls waitpid(). To clear a stuck zombie, restart its parent so PID 1 adopts and reaps it!

### Short 2: What Kubernetes Exit Code 137 Actually Means!
**Hook:** Pod died mysteriously with Exit Code 137?
Linux encodes signal exits as 128 plus signal number! Since SIGKILL is signal 9, 128 + 9 equals 137! In Kubernetes, Exit 137 means either your container blew its memory limit (OOMKilled) OR took too long draining SIGTERM (143) before grace expired.

### Short 3: Stop Running kill -9 First on Production Apps!
**Hook:** Always typing kill -9 as soon as a server needs restarting?
SIGKILL (9) terminates the process instantly inside kernel space—no shutdown hooks, no closing database pools, and dirty in-memory buffers left unflushed! Always try SIGTERM (15) first so apps flush gracefully before reaching for hard kills.

### Short 4: Why Dockerfile Shell Form CMD Silently Breaks Graceful Shutdown!
**Hook:** Containers taking 30 full seconds to shut down on every deploy?
Writing CMD python app.py without JSON brackets wraps your app inside /bin/sh -c! On Linux, /bin/sh runs as PID 1 and often does NOT forward SIGTERM down to Python—causing Kubernetes to wait 30 seconds and SIGKILL it! Always use JSON exec form.

### Short 5: How cat huge.log | head -n 2 Finishes in 1 Millisecond!
**Hook:** Why doesn't piping a 10GB file into head -n 2 read all 10GB?
As soon as head reads 2 lines and exits, its pipe end closes! The moment the upstream producer writes line 3, the kernel fires SIGPIPE (signal 13, exit 141) killing the producer early so zero gigabytes are wasted!

### Short 6: Add --init (or tini) to Containers That Fork Subprocesses!
**Hook:** Running ffmpeg, Chrome, or Python workers inside Docker?
Any container spawning child processes needs a real PID 1 reaper! Standard Node or Python PID 1 rarely calls waitpid on adopted orphans. Pass --init in Docker or use tini as ENTRYPOINT so zombies vanish and SIGTERM propagates smoothly.

### Short 7: Watch Out When Mixing set -o pipefail With head!
**Hook:** Why did your strict bash script fail cleanly on grep | head -n 1?
In bash with set -o pipefail turned on, any stage exiting non-zero fails the entire line—even valid SIGPIPE 141 from head exiting early! Disable pipefail around intentional early-close pipes or drain cleanly.

### Short 8: Use ss -tulpn Instead of Obsolete netstat Today!
**Hook:** Still typing netstat on minimal Linux servers and getting command not found?
Modern distros dropped netstat years ago! Replace netstat -tulpn with ss -tulpn—part of iproute2—to inspect listening TCP/UDP sockets, owning PIDs, and kernel queues 10x faster via Netlink sockets.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`proc_pipe_lab.py`)
```python
"""Linux Process Lifecycle, Signals (SIGTERM/SIGKILL), Zombies & Pipe Stages Lab.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Process:
    pid: int
    ppid: int
    name: str
    state: str = "RUNNING"  # RUNNING, ZOMBIE, REAPED
    exit_code: int | None = None
    flushed_buffers: bool = True


class KernelProcessTable:
    def __init__(self) -> None:
        self.next_pid = 100
        self.procs: dict[int, Process] = {1: Process(1, 0, "systemd-init", "RUNNING")}

    def fork_child(self, ppid: int, name: str, dirty_buffer: bool = False) -> Process:
        if ppid not in self.procs or self.procs[ppid].state != "RUNNING":
            raise ProcessLookupError(f"Parent {ppid} not running")
        self.next_pid += 1
        p = Process(self.next_pid, ppid, name, "RUNNING", flushed_buffers=not dirty_buffer)
        self.procs[p.pid] = p
        return p

    def send_signal(self, pid: int, sig: int) -> Process:
        proc = self.procs[pid]
        if sig == 15:  # SIGTERM: graceful cleanup allowed
            proc.flushed_buffers = True
            proc.exit_code = 143  # 128 + 15
            proc.state = "ZOMBIE"
        elif sig == 9:  # SIGKILL: immediate kernel termination, no buffer flush
            proc.exit_code = 137  # 128 + 9
            proc.state = "ZOMBIE"
        elif sig == 0:  # clean exit 0
            proc.flushed_buffers = True
            proc.exit_code = 0
            proc.state = "ZOMBIE"
        # If parent vanished, reparent orphans to PID 1
        for child in self.procs.values():
            if child.ppid == pid:
                child.ppid = 1
        return proc

    def waitpid(self, ppid: int, target_pid: int) -> int:
        proc = self.procs[target_pid]
        if proc.ppid != ppid or proc.state != "ZOMBIE":
            raise ChildProcessError(f"Cannot reap pid={target_pid} from ppid={ppid} state={proc.state}")
        code = proc.exit_code if proc.exit_code is not None else 0
        proc.state = "REAPED"
        return code

    def zombie_pids(self) -> list[int]:
        return [p.pid for p in self.procs.values() if p.state == "ZOMBIE"]


def run_streaming_pipe(lines: list[str], consumer_limit: int) -> dict[str, object]:
    """Model head-like downstream EOF triggering SIGPIPE in upstream producer."""
    consumed: list[str] = []
    emitted = 0
    sigpipe_raised = False
    for line in lines:
        if len(consumed) >= consumer_limit:
            sigpipe_raised = True
            break
        emitted += 1
        consumed.append(line.strip())
    return {
        "consumed": consumed,
        "upstream_emitted": emitted,
        "sigpipe_triggered": sigpipe_raised,
        "producer_exit_code": 141 if sigpipe_raised else 0,  # 128 + 13 (SIGPIPE)
    }


if __name__ == "__main__":
    kern = KernelProcessTable()
    worker = kern.fork_child(1, "gunicorn-worker", dirty_buffer=True)
    sub = kern.fork_child(worker.pid, "ffmpeg-subtask", dirty_buffer=True)
    kern.send_signal(worker.pid, 9)  # SIGKILL worker before reaping sub
    print("sub_orphan_reparented_ppid:", kern.procs[sub.pid].ppid)
    print("worker_flushed_after_sigkill:", worker.flushed_buffers, "code:", worker.exit_code)
    print("zombies_before_waitpid:", kern.zombie_pids())
    reaped_code = kern.waitpid(1, worker.pid)
    print("reaped_code:", reaped_code, "zombies_after:", kern.zombie_pids())
    print("pipe_head_demo:", run_streaming_pipe(["a\n", "b\n", "c\n", "d\n"], consumer_limit=2))
```

**Line-by-Line Explanation:**
- **Line 16 (`state: str`):** Sets up the structured data or rule configuration used by the demo.
- **Line 17 (`exit_code: int | None`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`flushed_buffers: bool`):** Sets up the structured data or rule configuration used by the demo.
- **Line 22 (`__init__`):** Defines the core reusable function for this practical lab.
- **Line 23 (`self.next_pid`):** Sets up the structured data or rule configuration used by the demo.
- **Line 24 (`self.procs: dict[int, Process]`):** Sets up the structured data or rule configuration used by the demo.
