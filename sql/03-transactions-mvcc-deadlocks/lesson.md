# SQL Transactions

Send money from Ann to Ben. Save both changes, or none.

## What you will learn

- Save two changes together
- Go back after an error
- Understand locks and deadlocks

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id SQLite.SQLite`<br>`sqlite3 --version` |
| macOS | `brew install sqlite`<br>`sqlite3 --version` |
| Ubuntu | `sudo apt install sqlite3`<br>`sqlite3 --version` |

Official pages: <https://www.sqlite.org/> and <https://www.sqlite.org/lang_transaction.html>

## Theory

**Transaction.** A group of changes. All of them count, or none.

- `BEGIN` starts the group. In SQLite, `BEGIN IMMEDIATE` also takes the write lock at once.
- `COMMIT` saves everything.
- `ROLLBACK` goes back to the start.

**Lock.** Two people want to write. The first one gets the lock, and the second one waits. SQLite locks the full database for writing. PostgreSQL and MySQL (InnoDB) lock single rows.

**Deadlock.** One person holds Ann and waits for Ben. The other one holds Ben and waits for Ann. The database stops one of them. Take the rows always in the same order.

## Code

`bank.sql`

```sql
CREATE TABLE accounts (
  name  TEXT PRIMARY KEY,
  money INTEGER CHECK (money >= 0)
);

INSERT INTO accounts VALUES ('Ann', 100), ('Ben', 50);
```

`CHECK` is a rule: money can never be below zero.

`send.sql`

```sql
BEGIN IMMEDIATE;

UPDATE accounts SET money = money - 30
WHERE name = 'Ann';

UPDATE accounts SET money = money + 30
WHERE name = 'Ben';

COMMIT;
```

Both changes are saved together.

`too_much.sql`

```sql
BEGIN IMMEDIATE;

UPDATE accounts SET money = money + 500
WHERE name = 'Ben';

UPDATE accounts SET money = money - 500
WHERE name = 'Ann';

ROLLBACK;
```

The rule refuses the second update. `ROLLBACK` also takes back the first one.

`check.sql`

```sql
SELECT 'Ann: ' || iif(money = 70, 'OK', 'WRONG') FROM accounts WHERE name = 'Ann';
SELECT 'Ben: ' || iif(money = 80, 'OK', 'WRONG') FROM accounts WHERE name = 'Ben';
SELECT 'nothing lost: ' || iif(sum(money) = 150, 'OK', 'WRONG') FROM accounts;
```

The tests.

## Run it

```text
$ sqlite3 bank.db
sqlite> .read bank.sql
sqlite> .read send.sql
sqlite> SELECT * FROM accounts;
Ann|70
Ben|80
sqlite> .read too_much.sql
Runtime error near line 6: CHECK constraint failed: money >= 0 (19)
sqlite> SELECT * FROM accounts;
Ann|70
Ben|80
```

## Test it

```text
sqlite> .read check.sql
Ann: OK
Ben: OK
nothing lost: OK
```

## Common mistakes

- **Two changes without a transaction.** If the program stops in the middle, the money is lost.
- **A long transaction.** Do not send emails or call websites inside. Others must wait.
- **`database is locked`.** Set `PRAGMA busy_timeout = 5000;`, so that SQLite waits.
- **An error, and no `ROLLBACK`.** The transaction stays open, and others wait.

## Practice

1. Send 20 from Ben to Ann.
2. Add a third person, Sam, with 0.
3. Delete all rows inside a transaction, and go back with `ROLLBACK`.

## Solutions

1. `BEGIN IMMEDIATE;`, take 20 from Ben, give 20 to Ann, `COMMIT;`

2. `INSERT INTO accounts VALUES ('Sam', 0);` One statement is already a small transaction.

3. `BEGIN; DELETE FROM accounts; ROLLBACK;` All rows are back.

## Interview questions

**What does ACID mean?**
Atomicity: all or nothing. Consistency: the rules stay true. Isolation: users do not disturb each other. Durability: saved data stays, also after a crash.

**What is a deadlock?**
Two transactions wait for each other.

**How do you avoid it?**
Same order of rows, short transactions, and try again when the database stops one.

**What is the difference between COMMIT and ROLLBACK?**
`COMMIT` saves the changes. `ROLLBACK` throws them away.

**What is MVCC?**
The database keeps older versions of rows, so that people can read while someone writes. PostgreSQL works like this. SQLite is similar in WAL mode.

## Next lesson

[Merge and rebase](../../git/02-rebase-vs-merge-conflict-recovery/lesson.md) in git.

## Extra

`transactions_lock_lab.py` is a longer example with Python.
