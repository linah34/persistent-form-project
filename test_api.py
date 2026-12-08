import unittest
from unittest.mock import patch, MagicMock
import api

# Inspired by https://www.pythontutorials.net/blog/unit-testing-a-python-app-that-uses-the-requests-library/#project-setup
class TestSearchBooks(unittest.TestCase):
    @patch("api.requests.get")
    def test_search_builds_books(self, mock_get):
        fake = MagicMock()
        fake.status_code = 200
        fake.json.return_value = {"docs": [
            {"title": "A Hitchhiker's Guide to the Galaxy", "author_name": ["Douglas Adams"], "first_publish_year": 1979, "cover_i": 7},
            {"title": "Just Title"},
        ]}
        mock_get.return_value = fake

        books = api.search_books("anything")
        self.assertEqual(len(books), 2)
        self.assertEqual(books[0].title, "A Hitchhiker's Guide to the Galaxy")

    def test_search_handles_error(self):
        with patch("api.requests.get") as mock_get:
            fake = MagicMock()
            fake.status_code = 404 # Not Found
            mock_get.return_value = fake

            books = api.search_books("anything")
            self.assertEqual(books, [])

    def test_filter_books_by_year(self):
        books = [
            api.Book("Book1", ["Author1"], 2000),
            api.Book("Book2", ["Author2"], 2001),
            api.Book("Book3", ["Author3"], 2000),
        ]
        filtered = api.filter_books_by_year(books, 2000)
        self.assertEqual(len(filtered), 2)
        self.assertTrue(all(book.publication_year == 2000 for book in filtered))

    def test_filter_books_by_author(self):
        books = [
            api.Book("Book1", ["Author1"], 2000),
            api.Book("Book2", ["Author2"], 2001),
            api.Book("Book3", ["Author1"], 2002),
        ]
        filtered = api.filter_books_by_author(books, "author1")
        self.assertEqual(len(filtered), 2)
        self.assertTrue(all("author1" in [a.lower() for a in book.author] for book in filtered))

    def test_filter_books_by_title(self):
        books = [
            api.Book("The Great Gatsby", ["F. Scott Fitzgerald"], 1925),
            api.Book("Little Women", ["Louisa May Alcott"], 1861),
            api.Book("Great Expectations", ["Charles Dickens"], 1861),
        ]
        filtered = api.filter_books_by_title(books, "great")
        self.assertEqual(len(filtered), 2)
        self.assertTrue(all("great" in book.title.lower() for book in filtered))

if __name__ == "__main__":
    unittest.main()