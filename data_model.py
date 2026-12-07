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

        
if __name__ == "__main__":
    model = SQLModel()