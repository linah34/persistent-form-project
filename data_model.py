import sqlite3
from models import Book

DB_FILE = "bookcorner.db"


class SQLModel:
    """This class handles the reading and writing of the app's data,
    including users, liked and saved books in the database, using SQLite."""
    