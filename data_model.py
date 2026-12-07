import sqlite3
from models import Book

DB_FILE = "bookcorner.db"


class SQLModel:
    """This class handles the reading and writing of the app's data,
    including users, liked and saved books in the database, using SQLite."""

    def __init__(self, db_path=DB_FILE):
        """Opens a connection to the database file and turns on foreign
        keys so that tables stay linked together correctly."""
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA foreign_keys = ON")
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


if __name__ == "__main__":
    model = SQLModel()
    print(model.add_user("testuser", "fakehash"))
    print(model.add_user("testuser", "otherhash"))
    print(model.get_user('testuser'))