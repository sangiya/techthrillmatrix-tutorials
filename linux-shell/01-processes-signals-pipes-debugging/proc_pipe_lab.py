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
