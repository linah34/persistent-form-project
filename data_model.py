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
        and saves)."""
        cur = self.conn.cursor()
        cur.execute('''CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )''')

        cur.execute('''CREATE TABLE books (
            book_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            publication_year INTEGER,
            cover_id INTEGER
        )''')

        cur.execute('''CREATE TABLE book_authors (
            book_id INTEGER,
            author_name TEXT,
            PRIMARY KEY (book_id, author_name),
            FOREIGN KEY (book_id) REFERENCES books(book_id)
        )''')

        cur.execute('''CREATE TABLE likes (
            user_id INTEGER,
            book_id INTEGER,
            PRIMARY KEY (user_id, book_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (book_id) REFERENCES books(book_id)
        )''')

        cur.execute('''CREATE TABLE saves (
            user_id INTEGER,
            book_id INTEGER,
            status TEXT NOT NULL,
            PRIMARY KEY (user_id, book_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (book_id) REFERENCES books(book_id)
        )''')

        self.conn.commit()

    def add_user(self, username, password_hash):
        """Saves a new user to the database and returns the new user_id,
        or None if the username has already been taken."""
        if self.get_user(username):
            return None
        cur = self.conn.cursor()
        cur.execute("INSERT INTO users (username, password_hash) "
                    "VALUES (?, ?)", (username, password_hash))
        self.conn.commit()
        return self.get_user(username)[0]

    def get_user(self, username):
        """Finds a user by their username and returns the rows: user_id,
        username, password_hash or None if there is no such user."""
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        result = cur.fetchall()
        return result[0] if result else None

    def get_users(self):
        """Returns a list of all users in the database."""
        cur = self.conn.cursor()
        cur.execute("SELECT user_id, username FROM users ORDER BY username")
        rows = cur.fetchall()
        return rows

    # Used for testing purposes only
    def _remove_user(self, user_id):
        """Deletes a user and all their likes and saves from the database."""
        cur = self.conn.cursor()
        cur.execute("DELETE FROM likes WHERE user_id = ?", (user_id,))
        cur.execute("DELETE FROM saves WHERE user_id = ?", (user_id,))
        cur.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
        self.conn.commit()

    def add_book(self, book):
        """Saves a book and its authors if not already stored and returns
        the book_id."""
        book_id = self.find_book(book)
        if book_id is not None:
            return book_id
        cur = self.conn.cursor()
        cur.execute("INSERT INTO books (title, publication_year, cover_id) "
                    "VALUES (?, ?, ?)",
                    (book.title, book.publication_year, book.cover_id))
        self.conn.commit()
        book_id = self.find_book(book)
        for author in book.author:
            cur.execute("INSERT INTO book_authors "
                        "(book_id, author_name) VALUES (?, ?)",
                        (book_id, author))
        self.conn.commit()
        return book_id

    def find_book(self, book):
        """Returns the book_id of a stored book, or None if it isn't
        stored yet."""
        cur = self.conn.cursor()
        cur.execute("SELECT book_id FROM books WHERE title = ? "
                    "AND publication_year = ?",
                    (book.title, book.publication_year))
        result = cur.fetchall()
        return result[0][0] if result else None

    def is_liked(self, user_id, book_id):
        """Returns True if the user has liked this book."""
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM likes WHERE user_id = ? "
                    "AND book_id = ?", (user_id, book_id))
        rows = cur.fetchall()
        return len(rows) > 0

    def add_like(self, user_id, book):
        """Saves that a user has liked a book, adds the book first if needed
        and returns the book_id."""
        book_id = self.add_book(book)
        if not self.is_liked(user_id, book_id):
            cur = self.conn.cursor()
            cur.execute("INSERT INTO likes (user_id, book_id) "
                        "VALUES (?, ?)", (user_id, book_id))
            self.conn.commit()
        return book_id

    def remove_like(self, user_id, book_id):
        """Removes a user's like on a book."""
        cur = self.conn.cursor()
        cur.execute("DELETE FROM likes WHERE user_id = ? "
                    "AND book_id = ?", (user_id, book_id))
        self.conn.commit()

    def get_authors(self, book_id):
        """Returns a list of the author names for a book."""
        cur = self.conn.cursor()
        cur.execute("SELECT author_name FROM book_authors "
                    "WHERE book_id = ?", (book_id,))
        rows = cur.fetchall()
        return [row[0] for row in rows]

    def get_liked_books(self, user_id):
        """Returns the user's liked books as Book objects."""
        cur = self.conn.cursor()
        cur.execute("SELECT books.book_id, title, publication_year, cover_id "
                    "FROM books JOIN likes ON books.book_id = likes.book_id "
                    "WHERE likes.user_id = ? ORDER BY title", (user_id,))
        rows = cur.fetchall()
        books = []
        for book_id, title, year, cover_id in rows:
            book = Book(title, self.get_authors(book_id), year, cover_id)
            book.book_id = book_id
            books.append(book)
        return books

    def is_saved(self, user_id, book_id):
        """Returns True if the user has saved this book."""
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM saves WHERE user_id = ? "
                    "AND book_id = ?",
                    (user_id, book_id))
        rows = cur.fetchall()
        return len(rows) > 0

    def add_save(self, user_id, book):
        """Saves a book to the user's saved list."""
        book_id = self.add_book(book)
        if not self.is_saved(user_id, book_id):
            cur = self.conn.cursor()
            cur.execute("INSERT INTO saves (user_id, book_id, status) "
                        "VALUES (?, ?, ?)",
                        (user_id, book_id, "want to read"))
            self.conn.commit()
        return book_id

    def remove_save(self, user_id, book_id):
        """Removes a saved book from the user's saved list."""
        cur = self.conn.cursor()
        cur.execute("DELETE FROM saves WHERE user_id = ? "
                    "AND book_id = ?", (user_id, book_id))
        self.conn.commit()

    def get_saved_books(self, user_id):
        """Returns saved books as Book objects with status."""
        cur = self.conn.cursor()
        cur.execute("SELECT books.book_id, title, publication_year, "
                    "cover_id, status "
                    "FROM books JOIN saves ON books.book_id = saves.book_id "
                    "WHERE saves.user_id = ? ORDER BY title", (user_id,))
        rows = cur.fetchall()
        books = []
        for book_id, title, year, cover_id, status in rows:
            book = Book(title, self.get_authors(book_id), year, cover_id)
            book.book_id = book_id
            book.status = status
            books.append(book)
        return books

    def update_status(self, user_id, book_id, status):
        """Changes a saved book's reading status."""
        cur = self.conn.cursor()
        cur.execute("UPDATE saves SET status = ? WHERE user_id = ? "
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
    print(model.get_users())
