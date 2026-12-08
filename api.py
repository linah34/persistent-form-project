import requests
from models import Book

# Use the Open Library API to search for books and display results
# https://openlibrary.org/developers/api 

SEARCH_URL = "https://openlibrary.org/search.json"
COVER_URL = "https://covers.openlibrary.org/b/id/"
HEADER = {
    'User-Agent': 'BookCorner/1.0 (myemail@example.com)'
}

# For the search bar
def search_books(query, limit=10):
    """
    Search for books using the Open Library API.
    Use https://freeapihub.com/apis/open-library.

    param query: The search query (e.g., book title, author).
    param limit: The maximum number of results to return (default is 10).
    return: A list of Book objects containing book information (title, author, publication year, cover ID).
    """
    params = {
        'q': query,
        'limit': limit
    }
    response = requests.get(SEARCH_URL, params=params, headers=HEADER)

    if response.status_code == 200: # aka if request was successful
        data = response.json()
        books = []
        for doc in data.get('docs', []): 
            book_info = Book(
                title=doc.get('title'),
                author=doc.get('author_name', []),
                publication_year=doc.get('first_publish_year'),
                cover_id=doc.get('cover_i')
            )
            books.append(book_info)
        return books
    else:
        print(f"Error: {response.status_code}")
        return []

# For the search bar filters
def filter_books_by_year(books, year):
    """
    Filter a list of Book objects by publication year.

    param books: A list of Book objects.
    param year: The publication year to filter by.
    return: A list of Book objects published in the specified year.
    """
    filtered_books = []
    for book in books:
        if book.publication_year == year:
            filtered_books.append(book)
    return filtered_books

def filter_books_by_author(books, author_name):
    """
    Filter a list of Book objects by author name.

    param books: A list of Book objects.
    param author_name: The author name to filter by (case-insensitive).
    return: A list of Book objects written by the specified author.
    """
    filtered_books = []
    for book in books:
        if any(author_name.lower() in author.lower() for author in book.author):
            filtered_books.append(book)
    return filtered_books

def filter_books_by_title(books, title):
    """
    Filter a list of Book objects by title.

    param books: A list of Book objects.
    param title: The title to filter by (case-insensitive).
    return: A list of Book objects with titles containing the specified string.
    """
    filtered_books = []
    for book in books:
        if title.lower() in book.title.lower():
            filtered_books.append(book)
    return filtered_books

# For the cover image conversion
def get_cover_info(cover_id, size='M'):
    """
    Get the cover image for a book using the Open Library Covers API.

    param cover_id: The cover ID of the book.
    param size: The size of the cover image ('S', 'M', 'L').
    return: The binary content of the cover image, or None if not found.
    """
    if cover_id:
        url = f"{COVER_URL}{cover_id}-{size}.jpg"
        response = requests.get(url, headers=HEADER)
        if response.status_code == 200:
            return response.content  # Return binary content of image
        else:
            print(f"Error fetching cover image: {response.status_code}")
            return None
    else:
        return None

# For testing purposes
def display_books(books):
    """
    Display a list of books with their details.

    param books: A list of Book objects.
    """
    for book in books:
        print(f"Title: {book.title}, Author: {', '.join(book.author)}, Publication Year: {book.publication_year}")

if __name__ == "__main__":
    results = search_books("lord of the rings", limit=5)
    display_books(results)

    # Testing for content to convert later: success
    # for book in results:
    #     print(get_cover_info(book.cover_id, size='M'))  # Fetch cover image for each book

    results = search_books("harry potter", limit=5)
    display_books(results)