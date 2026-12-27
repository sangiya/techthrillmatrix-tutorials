BEGIN IMMEDIATE;

UPDATE accounts SET money = money + 500
WHERE name = 'Ben';

UPDATE accounts SET money = money - 500
WHERE name = 'Ann';

ROLLBACK;
