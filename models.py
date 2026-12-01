
class Book:
    def __init__(self, title, author, publication_year, cover_id=None):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.cover_id = cover_id  # Initialize cover_id to None or the provided value

    def __str__(self):
        return f"{self.title} by {self.author} ({self.publication_year})"
