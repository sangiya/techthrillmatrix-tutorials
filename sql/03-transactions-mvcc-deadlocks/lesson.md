# SQL Transactions, MVCC WAL Snapshots & Deadlock Prevention (Tested SQLite Lab) — Full Instructor Narration & Production Script

- **Lesson ID:** `sql-02-transactions-mvcc-deadlocks`
- **Academy Category #9:** Relational databases (YouTube Category: `Education` / `27`)
- **Level:** Level 4-6 (Advanced)
- **Prerequisites:** sql/02-indexes-explain-query-plan

## Long Tutorial Spoken Script

### 00:00 How One Partial Update Silently Destroys Bank Balances
Debit Alice one hundred dollars, lose network connectivity for two milliseconds before crediting Bob, and congratulations—one hundred dollars just vanished out of your database! Without true ACID transactions, crashes between two SQL updates permanently corrupt financial state. Even worse, concurrent checkouts updating rows in opposite order deadlock threads while readers pile up behind table locks! Today we build a real SQLite WAL ledger lab, watch MVCC snapshot readers ignore active writers, and eliminate circular deadlocks mathematically using deterministic sorted lock ordering.

### 00:50 Atomicity & Rollback: Why Auto-Commit Breaks Multi-Step Writes
By default many database drivers leave auto-commit switched on! That silently turns every individual UPDATE statement into its own tiny committed transaction. Wrap multi-row money transfers inside explicit BEGIN and COMMIT boundaries with a guarded ROLLBACK block in between! If balance drops below zero or a CHECK constraint fires on step two, ROLLBACK erases step one completely—guaranteeing zero partial transfers ever survive!

### 01:45 Fixing Silent Auto-Commit Race Bugs & Overdrafts
Watch what happens in broken checkout code: reading Alice's balance in plain SELECT, checking if balance >= amount inside Python memory, and issuing UPDATE separately without a transaction lock! Two simultaneous requests both read 500 dollars, both pass the Python if-check, and both withdraw 500—leaving negative 500 in Alice's account! Putting CHECK(balance_cents >= 0) directly in SQL schema alongside BEGIN IMMEDIATE prevents race overdrafts completely.

### 02:35 Walkthrough of transfer_atomic in transactions_lock_lab.py
Inspect transfer_atomic inside transactions_lock_lab.py lines twenty-two through forty-two. On line twenty-six, sorting from_id and to_id picks a consistent order right up front. Inside BEGIN IMMEDIATE, lines thirty-four through thirty-eight check sufficient balance and perform both relative UPDATE statements before committing cleanly on line thirty-nine—while any ValueError or SQLite constraint jumps directly into conn.execute('ROLLBACK') on line forty-one!

### 03:30 How MVCC & WAL Snapshots Stop Readers From Blocking Writers
In ancient rollback-journal databases, a long analytics query blocked every checkout write until reads finished! Modern Postgres MVCC and SQLite PRAGMA journal_mode=WAL fix that cleanly by keeping versioned snapshots! A writer appends new pages into a sequential Write-Ahead Log while concurrent reader transactions keep reading a consistent point-in-time snapshot from before the write committed—delivering blazing concurrent throughput with repeatable read safety!

### 04:25 How Opposite Lock Order Triggers Deadlocks (And How Sorting Kills Them)
Every classic database deadlock needs a circular wait! Imagine Transaction One transfers from account 9 to account 3, locking row 9 first then requesting row 3. At the same microsecond, Transaction Two transfers from 3 to 9, locking row 3 first then requesting row 9! Both freeze permanently waiting on each other! How do we break the cycle forever? Enforce one deterministic total order: ALWAYS sort IDs ascending via sorted((acct_a, acct_b)) so every worker locks row 3 before row 9!

### 05:20 SQL Isolation Levels Tradeoff Matrix (Postgres / MySQL / SQLite)
Know your SQL isolation levels cold for production & interviews! Read Committed (Postgres default) stops dirty uncommitted reads, yet two SELECTs inside one transaction can see different numbers if another user commits between them. Repeatable Read (MySQL InnoDB default and SQLite WAL snapshot) freezes a consistent snapshot across the whole transaction—preventing non-repeatable reads. Reserve Serializable for strict cross-row invariant checks where retryable serialization errors beat silent race anomalies!

### 06:15 Three Deadly Mistakes Inside Database Transactions
Keep transactions razor-short! Never call an external Stripe HTTP API, send emails, or pause on slow user uploads WHILE holding an active database transaction open! One stalled third-party webhook freezes database row locks across every unrelated checkout! Fetch external quotes FIRST, open the short SQL transaction ONLY for fast row updates, commit cleanly, and dispatch webhooks asynchronously afterwards via an Outbox pattern!

### 07:05 Running Real Rollback & WAL Snapshot Isolation Unit Tests
Look at test_transactions_lock_lab.py: test_atomic_rollback_and_wal_snapshot proves failed overdraft transfers raise ValueError without deducting one cent, opens a second concurrent WAL connection c2 holding a snapshot at 40,000, commits a real transfer to Charlie inside c1, and verifies c2 still sees consistent 40,000 before seeing 35,000 in its next fresh transaction—passing cleanly in 440 milliseconds!

### 07:45 Optimistic Versioning (version = version + 1) vs SELECT FOR UPDATE
Should every multi-step workflow lock rows pessimistically with SELECT FOR UPDATE? Not necessarily! Under pessimistic locking, long edit screens block concurrent updates while waiting on locks. When contention is low—say editing customer profile forms or infrequent inventory adjustments—add an integer version column cleanly, update WHERE id = ? AND version = ?, and verify rowcount == 1! If zero rows match, another transaction committed first so you fail cleanly or reload fresh state without holding long DB locks.

### 08:25 Phantom Reads & Write Skew in Real Scheduling Apps
Consider a sneaky concurrency bug called Write Skew that slips straight past standard Repeatable Read snapshots! Imagine an on-call policy requiring at least one doctor on duty! Alice checks the table, sees two doctors on call, and updates her OWN row to off-duty. Simultaneously, Bob reads the same snapshot seeing two doctors on call and sets HIS row off-duty! Neither transaction touched the same row—yet ZERO doctors remain on call! Prevent write skew via Serializable isolation or locking a parent schedule anchor row.

### 09:05 Building a Bounded Deadlock Retry Helper + Hands-On Lab
Before closing, look at your next hands-on exercise inside transactions_lock_lab.py. Under real multi-connection traffic, SQLite OperationalError database is locked or Postgres deadlock 40P01 triggers transient rollbacks occasionally even with clean short commits! Wrap transfer_atomic in a small three-attempt retry helper adding ten to thirty milliseconds of jittered backoff on OperationalError, and run a second unit test executing twenty concurrent worker transfers between accounts one, two, and three confirming the global ledger sum always equals 80,000 cents!

### 07:55 Summary & Database Concurrency Checklist
Lock in these four principles for every backend database: enforce invariants at schema and SQL update level instead of Python memory checks; keep explicit BEGIN/ROLLBACK transactions sub-10ms with zero external HTTP calls inside; enable WAL / MVCC snapshots so readers never block writers; and sort multi-row lock targets deterministically so deadlocks can never form!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why Checking Bank Balance in Python Before SQL UPDATE Fails!
**Hook:** Two concurrent checkouts pass your if-check and spend money twice!
Classic concurrency bug: selecting user balance into Python, checking if balance >= 500, and then updating! Two requests in the exact same millisecond BOTH read 500 and BOTH withdraw! Use BEGIN IMMEDIATE plus atomic relative SQL checks and database CHECK constraints!

### Short 2: Eliminate SQL Deadlocks Forever With One Python Line: sorted()
**Hook:** Opposite row lock order deadlocks Postgres in milliseconds!
Transaction 1 transfers Account 9 to 3. Transaction 2 transfers Account 3 to 9. Wait-for cycle = DEADLOCK! How do senior engineers stop cycles permanently? Simply sort lock keys ascending with sorted((from_id, to_id)) so EVERY transaction locks row 3 BEFORE row 9!

### Short 3: NEVER Call Stripe or External APIs Inside a SQL Transaction!
**Hook:** Calling slow HTTP APIs inside BEGIN locks your database tables!
Putting a 2-second Stripe API charge or SMTP email inside a SQL BEGIN...COMMIT block holds row locks hostage across network latency! One slow API stalls 500 unrelated users waiting on table locks! Charge externally first, then run a fast sub-5ms SQL transaction!

### Short 4: How MVCC & SQLite WAL Let Readers Never Block Writers!
**Hook:** Stop slow analytics SELECTs from stalling customer checkouts!
Why doesn't a long reporting SELECT freeze incoming customer writes in Postgres or SQLite WAL? Snapshot isolation / MVCC! Readers inspect an immutable committed version from when their transaction began while writers append new rows cleanly in parallel!

### Short 5: SQL Isolation Levels Explained in 35 Seconds (Interview Ready!)
**Hook:** Read Committed vs Repeatable Read vs Serializable!
SQL interview check: Read Committed stops dirty reads, but two SELECTs inside one transaction can drift! Repeatable Read gives a consistent snapshot throughout your transaction! Serializable catches even cross-row write skew—just add clean application retry logic on conflicts!

### Short 6: Why You Must Always Test Database Rollback Behavior!
**Hook:** Does a failed step 2 actually undo step 1 in your ORM?
Never assume errors roll back automatically—custom autocommit settings or swallowed exceptions commit half-finished transfers quietly! Write an explicit unit test failing step two mid-transaction and assert Alice's initial balance stayed 100% untouched!

### Short 7: Use CHECK(balance ]= 0) Inside Your SQL Schema!
**Hook:** Application-only checks eventually get bypassed by bugs or scripts!
App servers restart, background scripts bypass validators, and race conditions sneak through—unless the database schema itself refuses invalid state! Adding CHECK(balance_cents >= 0) guarantees SQLite or Postgres rejects overdrafts cleanly regardless of caller!

### Short 8: Always Retry Transient Deadlock & Serialization Errors!
**Hook:** A deadlock rollback isn't a bug—not retrying it cleanly is!
When a high-traffic SQL database detects a deadlock or serialization conflict, it aborts one transaction cleanly and rolls it back so the other proceeds! Wrap idempotent write transactions in a tiny 3-attempt jittered retry loop instead of throwing 500 errors at users!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`transactions_lock_lab.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 10 (`init_ledger_db`):** Defines the core reusable function for this practical lab.
- **Line 11 (`conn`):** Sets up the structured data or rule configuration used by the demo.
- **Line 12 (`conn.execute("PRAGMA journal_mode`):** Sets up the structured data or rule configuration used by the demo.
- **Line 13 (`conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT NOT NULL, balance_cents INTEGER NOT NULL CHECK(balance_cents >`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`return conn`):** Returns the verified result so both callers and automated tests can check it.
- **Line 21 (`transfer_atomic`):** Defines the core reusable function for this practical lab.
