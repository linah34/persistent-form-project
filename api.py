import requests
from models import Book

# Use the Open Library API to search for books and display results
# https://openlibrary.org/developers/api 

SEARCH_URL = "https://openlibrary.org/search.json"
COVER_URL = "https://covers.openlibrary.org/b/id/"
HEADER = {
    'User-Agent': 'BookCorner/1.0 (myemail@example.com)'
}

def search_books(query, limit=10):
    """
    Search for books using the Open Library API.
    Use https://freeapihub.com/apis/open-library.

    param query: The search query (e.g., book title, author).
    param limit: The maximum number of results to return (default is 10).
    return: A list of dictionaries containing book information (title, author, publication year, cover ID).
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
                author_name=doc.get('author_name', []),
                first_publish_year=doc.get('first_publish_year'),
                cover_id=doc.get('cover_i')
            )
            books.append(book_info)
        return books
    else:
        print(f"Error: {response.status_code}")
        return []

if __name__ == "__main__":
    results = search_books("lord of the rings", limit=5)
    for book in results:
        print(book)

    results = search_books("harry potter", limit=5)
    for book in results:
        print(book)