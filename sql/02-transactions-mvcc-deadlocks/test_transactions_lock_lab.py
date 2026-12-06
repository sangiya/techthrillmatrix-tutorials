from pathlib import Path
import sqlite3
import tempfile
import unittest

from transactions_lock_lab import init_ledger_db, plan_deterministic_locks, transfer_atomic


class TransactionsLockTests(unittest.TestCase):
    def test_atomic_rollback_and_wal_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "ledger.sqlite"
            c1 = init_ledger_db(db)
            transfer_atomic(c1, 1, 2, 10000)

            with self.assertRaises(ValueError):
                transfer_atomic(c1, 2, 3, 999999)

            balances = dict(c1.execute("SELECT id, balance_cents FROM accounts").fetchall())
            self.assertEqual(balances[1], 40000)
            self.assertEqual(balances[2], 30000)

            # Separate reader sees consistent committed state under WAL snapshot isolation
            c2 = sqlite3.connect(str(db), isolation_level=None)
            c2.execute("BEGIN")
            snap_before = c2.execute("SELECT balance_cents FROM accounts WHERE id = 1").fetchone()[0]
            transfer_atomic(c1, 1, 3, 5000)
            snap_during = c2.execute("SELECT balance_cents FROM accounts WHERE id = 1").fetchone()[0]
            c2.execute("COMMIT")
            snap_after = c2.execute("SELECT balance_cents FROM accounts WHERE id = 1").fetchone()[0]
            self.assertEqual(snap_before, 40000)
            self.assertEqual(snap_during, 40000)
            self.assertEqual(snap_after, 35000)
            c2.close()
            c1.close()

    def test_deterministic_lock_order_avoids_cycles(self):
        p1 = plan_deterministic_locks(10, 2)
        p2 = plan_deterministic_locks(2, 10)
        self.assertEqual(p1.ordered_pair, (2, 10))
        self.assertEqual(p1.ordered_pair, p2.ordered_pair)
        self.assertTrue(p1.deadlock_free)


if __name__ == "__main__":
    unittest.main()
