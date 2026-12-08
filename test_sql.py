import sqlite3
import unittest

from models import Book
from data_model import SQLModel

class TestSQLModel(unittest.TestCase):

    def setUp(self):
        """Set up a temporary database for testing."""
        self.db = SQLModel(":memory:")  # Use an in-memory database for testing

    def tearDown(self):
        """Close the database connection after each test."""
        self.db.conn.close()

    def test_add_and_get_user(self):
        """Test adding a user and retrieving it."""
        username = "testuser"
        password_hash = "hashedpassword"
        user_id = self.db.add_user(username, password_hash)
        self.assertIsNotNone(user_id)

        user = self.db.get_user(username)
        self.assertIsNotNone(user)
        self.assertEqual(user[1], username)
        self.assertEqual(user[2], password_hash)

    def test_add_and_get_book(self):
        """Test adding a book and retrieving it."""
        book = Book("Test Book", ["Author One", "Author Two"], 2021, 12345)
        book_id = self.db.add_book(book)
        self.assertIsNotNone(book_id)

        retrieved_book_id = self.db.get_book(book)
        self.assertEqual(retrieved_book_id, book_id)

    def test_add_like_and_check(self):
        """Test adding a like and checking if it's liked."""
        book = Book("Liked Book", ["Author"], 2020, 54321)
        book_id = self.db.add_book(book)
        user_id = self.db.add_user("liker", "password")

        self.db.add_like(user_id, book)
        self.assertTrue(self.db.is_liked(user_id, book_id))

    def test_add_save_and_check(self):
        """Test adding a save and checking if it's saved."""
        book = Book("Saved Book", ["Author"], 2019, 67890)
        book_id = self.db.add_book(book)
        user_id = self.db.add_user("saver", "password")

        self.db.add_save(user_id, book)
        self.assertTrue(self.db.is_saved(user_id, book_id))    

if __name__ == "__main__":
    unittest.main()
