SELECT count(*), sum(price)
FROM orders
WHERE customer = 42 AND status = 'paid';
