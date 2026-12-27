SELECT 'all rows: ' || iif(count(*) = 100000, 'OK', 'WRONG') FROM orders;
SELECT 'same answer: ' || iif(count(*) = 133, 'OK', 'WRONG')
FROM orders WHERE customer = 42 AND status = 'paid';
SELECT 'index exists: ' || iif(count(*) = 1, 'OK', 'WRONG')
FROM sqlite_master WHERE name = 'idx_customer_status';
