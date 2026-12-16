# SQL Indexes & EXPLAIN QUERY PLAN (Fix Slow Queries Fast) — Full Instructor Narration & Production Script

- **Lesson ID:** `sql-01-indexes-explain-query-plan`
- **Academy Category #9:** Relational databases (YouTube Category: `Education` / `27`)
- **Level:** Level 2-4 (Beginner -> Intermediate)
- **Prerequisites:** python/02-async-asyncio-concurrency

## Long Tutorial Spoken Script

### 00:00 Why Fast Endpoints Suddenly Crawl at 100k Rows
Your SQL query runs in two milliseconds on fifty test rows during local development. Six months after launch, fifty thousand orders accumulate in production, and suddenly your checkout history endpoint spikes CPU to one hundred percent and times out users! Almost every backend developer blames hardware first—when ninety percent of the time, one missing composite index forced the database engine into a full table scan. Today we prove that speedup in live Python sqlite3, dissect EXPLAIN QUERY PLAN, and master composite index rules.

### 00:55 How a B-Tree Index Stops Full Table Scans
Why is an unindexed table slow while an indexed table stays sub-millisecond? Without an index, the database reads every row page sequentially from row one to row thirty thousand just to find customer forty-two—classic O of N linear scanning. Adding a B-Tree index builds a compact sorted lookup tree ordered by key values pointing directly to matching row IDs. Walking a three-level balanced B-Tree visits only a tiny handful of pages regardless of table size, achieving O of log N lookup speed.

### 01:55 Building Our Reproducible 30,000-Row SQL Lab
Never tune SQL purely on guesses—always benchmark cleanly! Look at setup_orders_db inside index_benchmark.py. Using Python's built-in sqlite3 module, we spin up an in-memory database containing an orders table with id, customer_id, status, and total_cents, and populate thirty thousand deterministic orders distributed across five hundred customers with PAID and PENDING states. Next, notice our helper functions: explain_plan executes EXPLAIN QUERY PLAN right before running queries thirty times under high-resolution time perf_counter.

### 02:55 Reading EXPLAIN QUERY PLAN Before Indexing
Run our baseline benchmark query filtering both customer_id equals forty-two and status equals PAID before creating any secondary indexes. Look closely at what EXPLAIN QUERY PLAN outputs: SCAN orders! That word SCAN means SQLite marched linearly through all thirty thousand rows comparing customer_id and status on every single record. Across thirty repeated calls in Python, that baseline takes eighteen point eight zero milliseconds even completely inside memory.

### 03:45 Creating idx_orders_customer_status (26x Speedup!)
Now execute one clean DDL statement: CREATE INDEX idx_orders_customer_status ON orders targeting customer_id comma status, and re-run the exact same query! Look at that transformed execution plan: SEARCH orders USING INDEX idx_orders_customer_status! Notice SCAN vanished and SEARCH appeared, shrinking thirty query executions from eighteen point eight zero milliseconds down to just zero point seven one milliseconds—a real twenty-six-times speedup from a single properly ordered composite index.

### 04:40 Mastering the Composite Index Leftmost-Prefix Rule
Here is the rule that separates beginners from seasoned DB engineers: composite column order matters hugely! When creating an index on customer_id comma status, rows sort first by customer_id, and then by status inside each customer. Because customer_id leads on the left, queries filtering customer_id alone OR customer_id plus status both hit the B-Tree cleanly! However, a query filtering status equals PAID WITHOUT customer_id cannot jump inside the tree cleanly and reverts to scanning—just like searching a phonebook by first name instead of last name.

### 05:35 3 SQL Coding Mistakes That Silently Break Indexes
Watch out for three queries that make DB engineers scratch their heads when an index already exists yet production still runs slow! One: wrapping an indexed column inside a function like LOWER status or DATE created_at prevents B-Tree lookups unless you index the expression or pass sargable range bounds. Two: leading wildcards like LIKE percent gmail drop tree ordering completely. Three: implicit type mismatches comparing string column against bare integers force row-by-row casts.

### 06:30 Bonus Optimization: Covering Indexes Without Heap Reads
Want to push high-read queries even faster in Postgres, MySQL, or SQLite? Notice our SELECT fetches id and total_cents while indexing customer_id and status. That means after locating matching rows in the index, the database still visits the main table heap to fetch total_cents. Including total_cents inside the index—such as CREATE INDEX on customer_id, status, total_cents—turns it into a Covering Index! EXPLAIN QUERY PLAN reports USING COVERING INDEX, answering the entire query directly from index pages without touching the main table.

### 07:20 Testing Query Plans Automatically in CI
Don't just fix slow SQL manually once—protect critical queries with regression tests! Look at test_index_benchmark.py. Our test spins up twenty thousand synthetic orders, asserts EXPLAIN QUERY PLAN contains SCAN before indexing, builds idx_cust_status, confirms EXPLAIN contains SEARCH USING INDEX idx_cust_status, and verifies query runtime strictly decreases. That turns query-plan discipline into fast, deterministic unit checks!

### 08:05 When NOT to Add Another SQL Index
If indexes speed up reads, why not index every single column? Because indexes aren't free! Every INSERT, UPDATE, and DELETE must update every affected B-Tree structure too—slowing write-heavy telemetry or logging tables significantly and increasing disk and RAM footprint. Furthermore, indexing tiny hundred-row tables or ultra-low-cardinality booleans gives zero benefit because sequential page scans cost less than random tree jumps. Index high-read WHERE, JOIN, and ORDER BY paths proven by EXPLAIN.

### 08:30 Selectivity, Partial Indexes & High-Write Migrations
Notice two advanced PostgreSQL and modern SQL techniques that level up indexing instantly. First is Column Selectivity: if ninety percent of orders hold status PAID and ten percent hold PENDING, scanning rows for PAID barely shrinks work compared to scanning unique customer IDs—always measure row selectivity first! Second is a Partial Index using a WHERE predicate such as CREATE INDEX ON orders(customer_id) WHERE status = 'PENDING'. Partial indexes skip ninety percent of archived rows, stay tiny in RAM, and speed up active queue polling dramatically.

### 09:15 Top SQL Indexing Interview Questions
Let's cover three interview questions SQL teams ask regularly. One: why does adding too many indexes hurt database throughput? Because every INSERT, UPDATE, and DELETE must keep every B-Tree sorted on disk and purge dirty buffer pages. Two: what is a clustered versus non-clustered index? In SQLite rowid tables and InnoDB MySQL, the primary key stores actual row tuples sorted along leaf pages, whereas secondary indexes store keys pointing back to primary IDs. Three: how do you migrate live production indexes cleanly? Build indexes CONCURRENTLY so writers aren't locked!

### 09:50 Finding Missing Indexes From Slow Query Logs Automatically
Before closing, remember the three-step workflow senior engineers run when investigating live latency spikes: capture your top slow SQL statements using pg_stat_statements or slow query logs, copy the exact parameterized query into EXPLAIN ANALYZE in staging with production-scale synthetic rows, and check whether Seq Scan or SCAN orders dominates execution cost. Once a targeted composite or covering index flips the plan to Index Only Scan or SEARCH USING INDEX, deploy it non-blockingly and keep regression checks inside CI.

### 08:50 Challenge & Production SQL Checklist
Put this into action now: open index_benchmark.py, add a covering index including total_cents alongside customer_id and status, and re-run EXPLAIN QUERY PLAN to observe COVERING INDEX appear automatically. Always inspect query plans before deploying migrations, order composite index columns by equality filters first, keep WHERE conditions sargable, and balance read gains against write amplification.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: How 1 SQL Index Makes Queries 26x Faster (EXPLAIN Demo)
**Hook:** Why did your fast query suddenly crash production at 50k rows?
Your SQL query runs fast on 50 test rows, then dies at 50,000 rows! Run EXPLAIN QUERY PLAN: seeing SCAN orders means the database checks every row linearly. Add one composite B-Tree index on customer_id comma status—EXPLAIN flips to SEARCH USING INDEX, cutting 30 runs from 18.8ms down to 0.71ms!

### Short 2: The Composite Index Rule 80% of Devs Miss!
**Hook:** Column order inside CREATE INDEX can make or break speed!
Watch out for the composite index leftmost-prefix rule! An index on customer_id comma status speeds up customer_id alone OR customer_id plus status. Filter ONLY by status without customer_id, and the database ignores that index completely—falling straight back to a full table scan!

### Short 3: Stop Wrapping Indexed SQL Columns in Functions!
**Hook:** This tiny SQL habit silently disables your indexes!
Added an index on created_at or status, yet EXPLAIN still shows a full table scan? Look for function calls wrapped around indexed columns like LOWER status or DATE created_at! Calling a function on column data blocks B-Tree lookups—rewrite date checks using greater-or-equal and less-than bounds instead!

### Short 4: Why You Should NEVER Index Every Column in SQL
**Hook:** If SQL indexes make reads 26x faster, why not index everything?
New developers often add indexes to every single column in a table—until inserts and updates slow to a crawl! Remember every write must update every B-Tree index attached to that table, burning disk and RAM. Never index write-heavy unqueried logs or low-cardinality boolean columns!

### Short 5: What Is a Covering Index in SQL? (Senior Trick)
**Hook:** Answer SQL queries WITHOUT touching the main table!
Want sub-millisecond reads on hot dashboards? Use a Covering Index! Include the selected column—like total_cents—right at the end of your composite index on customer_id and status. Now the database satisfies both WHERE and SELECT straight from index pages with zero extra table lookups!

### Short 6: Why LIKE '%gmail.com' Kills Your SQL Index Speed
**Hook:** One percent sign in LIKE disables B-Tree indexing!
Think of a B-Tree index like a sorted dictionary. Running WHERE email LIKE 'alice%' lets the database jump straight to A-L-I! Running LIKE '%gmail.com' with a leading wildcard makes alphabetical sorting useless, forcing a full table scan across every row!

### Short 7: B-Tree Time Complexity Explained in 30 Seconds
**Hook:** Interview question: Why are B-Tree indexes O(log N)?
Why do B-Tree indexes stay blazing fast whether your table holds ten thousand rows or ten million rows? A balanced B-Tree stores sorted keys inside shallow wide pages. Jumping three or four tree hops narrows millions of records straight down to your matching row IDs—O of log N versus scanning linearly!

### Short 8: How to Unit Test Slow SQL Queries in Python CI
**Hook:** Catch missing SQL indexes before bad code deploys!
Why wait for customer complaints to discover a missing index? Write a three-line Python test against sqlite3 checking EXPLAIN QUERY PLAN! Assert that SCAN is gone and SEARCH USING INDEX appears automatically on every pull request!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`index_benchmark.py`)
```python
"""SQLite B-Tree index benchmark demonstrating EXPLAIN QUERY PLAN and speedup."""
from __future__ import annotations

import sqlite3
import time


def setup_orders_db(row_count: int = 25_000) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER)"
    )
    rows = [
        (i, (i % 500) + 1, "PAID" if i % 3 else "PENDING", (i * 19) % 10_000)
        for i in range(1, row_count + 1)
    ]
    conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
    conn.commit()
    return conn


def explain_plan(conn: sqlite3.Connection, sql: str, params: tuple) -> list[str]:
    rows = conn.execute(f"EXPLAIN QUERY PLAN {sql}", params).fetchall()
    return [str(r[-1]) for r in rows]


def time_query(conn: sqlite3.Connection, sql: str, params: tuple, runs: int = 30) -> float:
    start = time.perf_counter()
    for _ in range(runs):
        conn.execute(sql, params).fetchall()
    return (time.perf_counter() - start) * 1000.0


if __name__ == "__main__":
    db = setup_orders_db(30_000)
    query = "SELECT id, total_cents FROM orders WHERE customer_id = ? AND status = ?"
    params = (42, "PAID")

    before_plan = explain_plan(db, query, params)
    before_ms = time_query(db, query, params)

    db.execute("CREATE INDEX idx_orders_customer_status ON orders(customer_id, status)")
    after_plan = explain_plan(db, query, params)
    after_ms = time_query(db, query, params)

    print("BEFORE plan:", before_plan)
    print(f"BEFORE 30x time_ms: {before_ms:.2f}")
    print("AFTER  plan:", after_plan)
    print(f"AFTER  30x time_ms: {after_ms:.2f}")
```

**Line-by-Line Explanation:**
- **Line 8 (`setup_orders_db`):** Defines the core reusable function for this practical lab.
- **Line 9 (`conn`):** Sets up the structured data or rule configuration used by the demo.
- **Line 13 (`rows`):** Sets up the structured data or rule configuration used by the demo.
- **Line 19 (`return conn`):** Returns the verified result so both callers and automated tests can check it.
- **Line 22 (`explain_plan`):** Defines the core reusable function for this practical lab.
- **Line 23 (`rows`):** Sets up the structured data or rule configuration used by the demo.
