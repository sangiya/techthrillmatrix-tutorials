import unittest

from proc_pipe_lab import KernelProcessTable, run_streaming_pipe


class TestProcPipeLab(unittest.TestCase):
    def test_sigterm_flushes_whereas_sigkill_skips_flush_and_reaps_zombie(self) -> None:
        k = KernelProcessTable()
        p1 = k.fork_child(1, "app-term", dirty_buffer=True)
        k.send_signal(p1.pid, 15)
        self.assertTrue(p1.flushed_buffers)
        self.assertEqual(p1.exit_code, 143)
        self.assertEqual(p1.state, "ZOMBIE")
        self.assertEqual(k.waitpid(1, p1.pid), 143)
        self.assertEqual(k.zombie_pids(), [])

        p2 = k.fork_child(1, "app-kill", dirty_buffer=True)
        k.send_signal(p2.pid, 9)
        self.assertFalse(p2.flushed_buffers)
        self.assertEqual(p2.exit_code, 137)

    def test_orphan_reparents_to_pid_1(self) -> None:
        k = KernelProcessTable()
        parent = k.fork_child(1, "supervisor")
        child = k.fork_child(parent.pid, "orphan-task")
        k.send_signal(parent.pid, 9)
        self.assertEqual(k.procs[child.pid].ppid, 1)

    def test_sigpipe_halts_upstream_producer_early(self) -> None:
        res = run_streaming_pipe(["l1", "l2", "l3", "l4", "l5"], consumer_limit=2)
        self.assertTrue(res["sigpipe_triggered"])
        self.assertEqual(res["upstream_emitted"], 2)
        self.assertEqual(res["producer_exit_code"], 141)


if __name__ == "__main__":
    unittest.main()
