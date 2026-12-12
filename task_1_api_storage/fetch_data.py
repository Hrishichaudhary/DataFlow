import requests


def fetch_books():
    
    url = "https://openlibrary.org/search.json?q=python&limit=10&fields=title,author_name,first_publish_year"

    response = requests.get(url, timeout=30)
    response.raise_for_status()
    # print(response.status_code)
    data = response.json()
    books = data["docs"]
    
    book_records = []
    for book in books:
        title = book.get("title")
        authors = book.get("author_name", [])
        author = ", ".join(authors)
        publication_year = book.get("first_publish_year")
        book_records.append((title, author, publication_year))
    return book_records