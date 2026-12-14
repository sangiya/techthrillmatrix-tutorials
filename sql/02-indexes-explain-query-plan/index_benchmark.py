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
