BEGIN IMMEDIATE;

UPDATE accounts SET money = money - 30
WHERE name = 'Ann';

UPDATE accounts SET money = money + 30
WHERE name = 'Ben';

COMMIT;
