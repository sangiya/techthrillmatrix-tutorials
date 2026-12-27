SELECT 'Ann: ' || iif(money = 70, 'OK', 'WRONG') FROM accounts WHERE name = 'Ann';
SELECT 'Ben: ' || iif(money = 80, 'OK', 'WRONG') FROM accounts WHERE name = 'Ben';
SELECT 'nothing lost: ' || iif(sum(money) = 150, 'OK', 'WRONG') FROM accounts;
