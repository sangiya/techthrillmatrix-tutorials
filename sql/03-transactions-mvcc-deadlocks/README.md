# SQL Transactions

Send money from Ann to Ben. Save both changes, or none.

- [Study notes, setup, practice and interview questions](./lesson.md)
- [`bank.sql`](./bank.sql)
- [`send.sql`](./send.sql)
- [`too_much.sql`](./too_much.sql)
- [`check.sql`](./check.sql)

Run the tests from this folder:

```bash
sqlite3 bank.db ".read bank.sql" ".read send.sql" ".read check.sql"
```

## Official References

- https://www.sqlite.org/lang_transaction.html
- https://www.postgresql.org/docs/current/tutorial-transactions.html
