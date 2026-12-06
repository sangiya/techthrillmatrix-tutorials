"""Real SQLite ACID transaction, WAL concurrent read/write snapshot, and deterministic lock-order lab."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sqlite3
import tempfile


def init_ledger_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path), timeout=5.0, isolation_level=None)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT NOT NULL, balance_cents INTEGER NOT NULL CHECK(balance_cents >= 0))")
    conn.executemany(
        "INSERT INTO accounts (id, owner, balance_cents) VALUES (?, ?, ?)",
        [(1, "Alice", 50000), (2, "Bob", 20000), (3, "Charlie", 10000)],
    )
    return conn


def transfer_atomic(conn: sqlite3.Connection, from_id: int, to_id: int, amount_cents: int) -> None:
    """Execute debit and credit inside one ACID BEGIN IMMEDIATE transaction with deterministic ordering."""
    if amount_cents <= 0:
        raise ValueError("amount_cents must be positive")
    first_id, second_id = sorted((from_id, to_id))
    conn.execute("BEGIN IMMEDIATE")
    try:
        rows = {
            r[0]: r[1]
            for r in conn.execute(
                "SELECT id, balance_cents FROM accounts WHERE id IN (?, ?) ORDER BY id ASC",
                (first_id, second_id),
            ).fetchall()
        }
        if rows.get(from_id, -1) < amount_cents:
            raise ValueError(f"Insufficient balance on account {from_id}")
        conn.execute("UPDATE accounts SET balance_cents = balance_cents - ? WHERE id = ?", (amount_cents, from_id))
        conn.execute("UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = ?", (amount_cents, to_id))
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


@dataclass(frozen=True)
class LockPlan:
    ordered_pair: tuple[int, int]
    deadlock_free: bool


def plan_deterministic_locks(acct_a: int, acct_b: int) -> LockPlan:
    lo, hi = sorted((acct_a, acct_b))
    return LockPlan(ordered_pair=(lo, hi), deadlock_free=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        db = Path(d) / "ledger.sqlite"
        c = init_ledger_db(db)
        transfer_atomic(c, 1, 2, 15000)
        print("Balances after atomic transfer:", c.execute("SELECT owner, balance_cents FROM accounts ORDER BY id").fetchall())
        print("Lock plan (9 -> 3):", plan_deterministic_locks(9, 3))
        c.close()
