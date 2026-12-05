# SQL Performance #1: Indexes & EXPLAIN QUERY PLAN

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Runtime:** Python 3.11+ (`sqlite3` standard library)

## Objectives
- Measure real table-scan vs B-Tree index search latency using Python `sqlite3` (`18.80ms` -> `0.71ms`).
- Read `EXPLAIN QUERY PLAN` output to confirm `SCAN` turns into `SEARCH USING INDEX`.
- Master leftmost-prefix column order in composite indexes (`customer_id, status`).
- Know when indexes slow down writes or fail on low-cardinality columns or wrapped functions.

## Run & Verify
```bash
python index_benchmark.py
python -m unittest test_index_benchmark.py -v
```

## Verified Output
```text
BEFORE plan: ['SCAN orders']
BEFORE 30x time_ms: 18.80
AFTER  plan: ['SEARCH orders USING INDEX idx_orders_customer_status (customer_id=? AND status=?)']
AFTER  30x time_ms: 0.71
Ran 1 test in 0.029s - OK
```
