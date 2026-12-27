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
