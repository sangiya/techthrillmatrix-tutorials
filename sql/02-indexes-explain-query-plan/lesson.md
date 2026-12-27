# SQL Indexes

Make a slow question fast. You use SQLite, a small free database.

## What you will learn

- See how the database searches
- Make an index with two columns
- Avoid three index mistakes

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id SQLite.SQLite`<br>`sqlite3 --version` |
| macOS | `brew install sqlite`<br>`sqlite3 --version` |
| Ubuntu | `sudo apt install sqlite3`<br>`sqlite3 --version` |

Official pages: <https://www.sqlite.org/> and <https://www.sqlite.org/queryplanner.html>

## Theory

**Index.** Think of a big book. Without an index, you read every page. The index at the end is a sorted list that tells you the page.

**SCAN and SEARCH.** `EXPLAIN QUERY PLAN` shows how the database works. `SCAN` reads all rows. `SEARCH` goes to the right rows.

**Order of the columns.** An index on `(customer, status)` is sorted by customer first. It helps for `customer`, and for `customer` with `status`. It does not help for `status` alone.

## Code

`shop.sql`

```sql
CREATE TABLE orders (
  id       INTEGER PRIMARY KEY,
  customer INTEGER,
  status   TEXT,
  price    INTEGER
);

WITH RECURSIVE n(i) AS (
  SELECT 1 UNION ALL
  SELECT i + 1 FROM n WHERE i < 100000
)
INSERT INTO orders
SELECT i, i % 500, iif(i % 3, 'paid', 'open'), i % 90 FROM n;
```

Makes 100,000 orders for 500 customers. Two of three orders are paid.

`question.sql`

```sql
SELECT count(*), sum(price)
FROM orders
WHERE customer = 42 AND status = 'paid';
```

The slow question.

`index.sql`

```sql
CREATE INDEX idx_customer_status
ON orders (customer, status);
```

The index with two columns.

`check.sql`

```sql
SELECT 'all rows: ' || iif(count(*) = 100000, 'OK', 'WRONG') FROM orders;
SELECT 'same answer: ' || iif(count(*) = 133, 'OK', 'WRONG')
FROM orders WHERE customer = 42 AND status = 'paid';
SELECT 'index exists: ' || iif(count(*) = 1, 'OK', 'WRONG')
FROM sqlite_master WHERE name = 'idx_customer_status';
```

The tests.

## Run it

```text
$ sqlite3 shop.db
sqlite> .read shop.sql
sqlite> .read question.sql
133|5546

EXPLAIN QUERY PLAN SELECT count(*), sum(price) ...
QUERY PLAN
`--SCAN orders

sqlite> .read index.sql

EXPLAIN QUERY PLAN SELECT count(*), sum(price) ...
QUERY PLAN
`--SEARCH orders USING INDEX idx_customer_status (customer=? AND status=?)

Measured on our computer, average of 100 runs:
without index 1.85 ms, with index 0.02 ms
```

## Test it

```text
sqlite> .read check.sql
all rows: OK
same answer: OK
index exists: OK
```

## Common mistakes

- **A function on the column**, such as `lower(email) = ...`. The index has the old text. Save the text in small letters, or make an index on the expression.
- **A percent sign at the start**, such as `LIKE '%gmail.com'`. The index cannot help.
- **The first column of the index is missing** in the `WHERE`.
- **An index for every column.** Each index needs space and makes writing slower.

## Practice

1. Find all orders with the price 50. Is it `SCAN` or `SEARCH`?
2. Make an index for the price. Look at the plan again.
3. Delete the index.

## Solutions

1. `EXPLAIN QUERY PLAN SELECT * FROM orders WHERE price = 50;` shows `SCAN`.

2. `CREATE INDEX idx_price ON orders (price);` Now the plan shows `SEARCH`.

3. `DROP INDEX idx_price;` The orders stay.

## Interview questions

**What is an index?**
A sorted list that helps the database to find rows without reading the full table.

**Why not an index for every column?**
Each index needs space, and `INSERT`, `UPDATE` and `DELETE` get slower.

**What is a covering index?**
It has all columns of the question, so the database does not open the table.

**What is a composite index?**
An index with two or more columns. The first column is the most important.

**How do you see the plan in PostgreSQL?**
With `EXPLAIN`, or `EXPLAIN ANALYZE` to run it and see real times.

## Next lesson

[Transactions](../03-transactions-mvcc-deadlocks/lesson.md): send money safely.

## Extra

`index_benchmark.py` measures the time with Python.
