import os
import sqlite3
from models import Book

DB_FILE = "bookcorner.db"


class SQLModel:
    """This class handles the reading and writing of the app's data,
    including users, liked and saved books in the database, using SQLite."""

    def __init__(self, db_path=DB_FILE):
        """Opens a connection to the database file and creates the tables
        the first time the application runs."""
        first_run = not os.path.exists(db_path)
        self.conn = sqlite3.connect(db_path)
        if first_run:
            self.create_tables()

    def create_tables(self):
        """Creates the database tables (users, books, book_authors, likes
        and saves) if they don't already exist."""
        cur = self.conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            publication_year INTEGER,
            cover_id INTEGER
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS book_authors (
            book_id INTEGER,
            author_name TEXT,
            PRIMARY KEY (book_id, author_name),
            FOREIGN KEY (book_id) REFERENCES books(book_id)
                ON DELETE CASCADE
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS likes (
            user_id INTEGER,
            book_id INTEGER,
            PRIMARY KEY (user_id, book_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
                ON DELETE CASCADE,
            FOREIGN KEY (book_id) REFERENCES books(book_id)
                ON DELETE CASCADE
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS saves (
            user_id INTEGER,
            book_id INTEGER,
            status TEXT DEFAULT 'want to read',
            PRIMARY KEY (user_id, book_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
                ON DELETE CASCADE,
            FOREIGN KEY (book_id) REFERENCES books(book_id)
                ON DELETE CASCADE
        )''')

        self.conn.commit()

    def add_user(self, username, password_hash):
        """Saves a new user to the database and returns the new user_id,
        or None if the username has already been taken."""
        cur = self.conn.cursor()
        try:
            cur.execute("INSERT INTO users (username, password_hash) "
                        "VALUES (?, ?)", (username, password_hash))
            self.conn.commit()
            return cur.lastrowid
        except sqlite3.IntegrityError:
            return None

    def get_user(self, username):
        """Finds a user by their username and returns the rows: user_id,
        username, password_hash or None if there is no such user."""
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cur.fetchone()

    def add_book(self, book):
        """Saves a book and its authors if not already stored and returns
        the book_id."""
        cur = self.conn.cursor()
        cur.execute("SELECT book_id FROM books WHERE title = ? "
                    "AND publication_year IS ?",
                    (book.title, book.publication_year))
        row = cur.fetchone()
        if row:
            return row[0]
        cur.execute("INSERT INTO books (title, publication_year, cover_id) "
                    "VALUES (?, ?, ?)",
                    (book.title, book.publication_year, book.cover_id))
        book_id = cur.lastrowid
        for author in book.author:
            cur.execute("INSERT OR IGNORE INTO book_authors "
                        "(book_id, author_name) VALUES (?, ?)",
                        (book_id, author))
        self.conn.commit()
        return book_id

    def add_like(self, user_id, book):
        """Saves that a user has liked a book, adds the book first if needed
        and returns the book_id."""
        book_id = self.add_book(book)
        self.conn.execute("INSERT OR IGNORE INTO likes (user_id, book_id) "
                          "VALUES (?, ?)", (user_id, book_id))
        self.conn.commit()
        return book_id

    def remove_like(self, user_id, book_id):
        """Removes a user's like on a book."""
        self.conn.execute("DELETE FROM likes WHERE user_id = ? "
                          "AND book_id = ?", (user_id, book_id))
        self.conn.commit()

    def get_authors(self, book_id):
        """Returns a list of the author names for a book."""
        rows = self.conn.execute("SELECT author_name FROM book_authors "
                                 "WHERE book_id = ?", (book_id,)).fetchall()
        return [row[0] for row in rows]

    def get_liked_books(self, user_id):
        """Returns the user's liked books as Book objects."""
        rows = self.conn.execute(
            "SELECT books.book_id, title, publication_year, cover_id "
            "FROM books JOIN likes ON books.book_id = likes.book_id "
            "WHERE likes.user_id = ? ORDER BY title", (user_id,)).fetchall()
        books = []
        for book_id, title, year, cover_id in rows:
            book = Book(title, self.get_authors(book_id), year, cover_id)
            book.book_id = book_id
            books.append(book)
        return books

    def add_save(self, user_id, book):
        """Saves a book to the user's saved list."""
        book_id = self.add_book(book)
        self.conn.execute("INSERT OR IGNORE INTO saves (user_id, book_id) "
                          "VALUES (?, ?)", (user_id, book_id))
        self.conn.commit()
        return book_id

    def remove_save(self, user_id, book_id):
        """Removes a saved book from the user's saved list."""
        self.conn.execute("DELETE FROM saves WHERE user_id = ? "
                          "AND book_id = ?", (user_id, book_id))
        self.conn.commit()

    def get_saved_books(self, user_id):
        """Returns saved books as Book objects with status."""
        rows = self.conn.execute(
            "SELECT books.book_id, title, publication_year, cover_id, status "
            "FROM books JOIN saves ON books.book_id = saves.book_id "
            "WHERE saves.user_id = ? ORDER BY title", (user_id,)).fetchall()
        books = []
        for book_id, title, year, cover_id, status in rows:
            book = Book(title, self.get_authors(book_id), year, cover_id)
            book.book_id = book_id
            book.status = status
            books.append(book)
        return books

    def update_status(self, user_id, book_id, status):
        """Changes a saved book's reading status."""
        self.conn.execute("UPDATE saves SET status = ? WHERE user_id = ? "
                          "AND book_id = ?", (status, user_id, book_id))
        self.conn.commit()

    def close(self):
        """Closes the connection to the database."""
        self.conn.close()


if __name__ == "__main__":
    model = SQLModel()
    print(model.add_user("testuser", "fakehash"))
    print(model.add_user("testuser", "otherhash"))
    print(model.get_user('testuser'))
