from langchain.tools import tool

@tool
def get_book_copies(book_name: str) -> str:
    """Get the number of available copies of a book."""
    books={
        "python": 5,
        "algorithms": 3,
        "ai": 8,
    }
    book_copies=books.get(book_name.lower())
    if book_copies is None:
        return f"I don't have any copies of {book_name}."

    return f"I have {book_copies} copies of {book_name}."
