# SQL Transactions, MVCC WAL Snapshots & Deadlock Prevention (Tested SQLite Lab)

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #9:** Relational databases | **YouTube Category:** Education (`27`)  
**Level:** Level 4-6 (Advanced) | **Prerequisites:** [`sql/01-indexes-explain-query-plan`](../../sql/01-indexes-explain-query-plan/README.md)

## Learning Objectives
- Guarantee debit + credit succeed together or roll back 100%
- Run non-blocking consistent reads alongside writers in WAL mode
- Eliminate opposite-order deadlocks via sorted account locking

## Everyday Intuition (Level 0-2 Beginner Entry)
Debit Alice one hundred dollars, lose network connectivity for two milliseconds before crediting Bob, and congratulations—one hundred dollars just vanished out of your database! Without true ACID transactions, crashes between two SQL updates permanently corrupt financial state. Even worse, concurrent checkouts updating rows in opposite order deadlock threads while readers pile up behind table locks! Today we build a real SQLite WAL ledger lab, watch MVCC snapshot readers ignore active writers, and eliminate circular deadlocks mathematically using deterministic sorted lock ordering.

## Internal Architecture & Flow (Level 3-4)
- **BEGIN IMMEDIATE**: Acquire Write Reservation
- **Check + Debit + Credit**: Enforce Balance Invariants
- **Exception -> ROLLBACK**: Zero Partial Corruptions
- **All Clear -> COMMIT**: Durable Ledger State
- **Reader Opens Snapshot**: Sees Balance = 40,000
- **Writer Runs Transfer**: Appends New Pages to WAL
- **Reader Re-Queries Same Tx**: Still Sees 40,000 (No Block!)
- **New Tx After Commit**: Reads Updated 35,000
- **Tx A & Tx B Both Sort IDs**: plan(9, 3) -> (3, 9)
- **Winner Acquires Row 3 First**: Then Row 9 Smoothly
- **Zero Circular Cycles Possible**: Deadlock-Free Guarantee
- **Tx 1 & Tx 2 Snapshot**: Both Count 2 Doctors On Call
- **Disjoint Row Updates**: Alice Sets Self Off; Bob Same
- **Serializable / Parent Lock**: Serializes Conflicting Checks

## When to Use vs. When to Avoid (Trade-off Matrix)
| Level | Stops | Tradeoff |
| --- | --- | --- |
| Read Committed | Dirty reads | Non-repeatable reads inside same Tx |
| Repeatable Read / WAL | Dirty + non-repeatable reads | Write-skew check on Postgres needs care |
| Serializable | All concurrency anomalies | App must retry serialization conflicts |

## Runnable Source Files & Verification Command
- **Source & Tests:** `test_transactions_lock_lab.py`, `transactions_lock_lab.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python transactions_lock_lab.py
Balances after atomic transfer: [('Alice', 35000), ('Bob', 35000), ('Charlie', 10000)]
```

## Common Mistakes & Production Fix
### Stop Read-Then-Write Race Overdrafts
**Problematic Pattern:**
```text
bal = select_bal(1)
if bal >= 500: update_bal(1, bal - 500)
```
**Production-Safe Pattern:**
```text
conn.execute('BEGIN IMMEDIATE')
# Atomic check + relative UPDATE ... balance_cents - ?
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `test_transactions_lock_lab.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `transactions_lock_lab.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does SQL Transactions, MVCC WAL Snapshots & Deadlock Prevention (Tested SQLite Lab) fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for SQL Transactions, MVCC WAL Snapshots & Deadlock Prevention (Tested SQLite Lab).

## Course Navigation
- **Prerequisites:** [`sql/01-indexes-explain-query-plan`](../../sql/01-indexes-explain-query-plan/README.md)
- **Next Lesson:** [`testing-qa/01-property-testing-contract-fuzzing`](../../testing-qa/01-property-testing-contract-fuzzing/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://www.postgresql.org/docs/current/mvcc.html
- https://www.postgresql.org/docs/current/transaction-iso.html
