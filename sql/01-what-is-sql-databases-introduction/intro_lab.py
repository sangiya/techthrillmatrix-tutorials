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
