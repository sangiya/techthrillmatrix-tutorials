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
