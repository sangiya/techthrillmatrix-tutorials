# SQL Basics: Find Available Library Books

## Start with a library question

A student wants to know which books are available to borrow. The library keeps a row for each book. SQL lets us ask the database for the rows we need.

## Rows and columns

In a books table, every row represents one book. The title column carries the name, and the available column says if the book can be borrowed.

## SELECT chooses what to return

The student needs the titles, so our query selects the title column. That gives one field from the table. It does not yet choose which books are available.

## FROM names the table

The books table is where the information lives. Put the two ideas together. Select title from books says which column we want and where to get it.

## WHERE filters the rows

Rain is available and Sun is already borrowed. Add where available equals one. The result includes Rain and leaves out Sun.

## ORDER BY organizes the result

If more than one available book matches, we can sort the results by title. Order by changes the order of matching rows. The where condition still decides which rows match.

## Run a real local SQL query

The practice program creates an in-memory SQLite table with two books. Run the query. It returns a list containing Rain because only that row is marked available.

## Predict another result

Suppose Sun is returned and its available value changes to one. The query now returns both Rain and Sun, sorted by title.

## Practice

Add one available book and one borrowed book to the model. Predict the sorted result before running the query.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://www.postgresql.org/docs/current/tutorial.html>

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Ask a database for available books."""

import sqlite3
from contextlib import closing


def available_titles(books):
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE books (title TEXT, available INTEGER)')
        db.executemany('INSERT INTO books VALUES (?, ?)', books)
        return [row[0] for row in db.execute(
            'SELECT title FROM books WHERE available = 1 ORDER BY title'
        )]


if __name__ == "__main__":
    print(available_titles([('Rain', 1), ('Sun', 0)]))
```

**Line-by-Line Explanation:**
- **Line 7 (`available_titles`):** Defines the core reusable function for this practical lab.
- **Line 11 (`return [row[0] for row in db.execute(`):** Returns the verified result so both callers and automated tests can check it.
- **Line 12 (`'SELECT title FROM books WHERE available`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 17:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Databases SQL (SQL Basics: Find Available Library Books) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Databases SQL, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Databases SQL implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
