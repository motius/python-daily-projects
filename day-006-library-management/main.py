"""Day 006: Library Management System.

Tutor and Writer: Ignatius
A small command-line library app demonstrating object-oriented programming.
"""

from dataclasses import asdict, dataclass
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("library.json")


@dataclass
class Book:
    """Represent one book and its borrowing state."""

    title: str
    author: str
    isbn: str
    borrowed: bool = False


class Library:
    """Manage books, borrowing, returns, and JSON persistence."""

    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = Path(data_file)
        self.books: dict[str, Book] = {}
        self.load()

    def add_book(self, title: str, author: str, isbn: str) -> Book:
        title, author, isbn = title.strip(), author.strip(), isbn.strip()
        if not title or not author or not isbn:
            raise ValueError("Title, author, and ISBN are required.")
        if isbn in self.books:
            raise ValueError("A book with this ISBN already exists.")
        book = Book(title, author, isbn)
        self.books[isbn] = book
        self.save()
        return book

    def search(self, term: str) -> list[Book]:
        term = term.strip().casefold()
        if not term:
            return []
        return [
            book for book in self.books.values()
            if term in book.title.casefold()
            or term in book.author.casefold()
            or term in book.isbn.casefold()
        ]

    def borrow(self, isbn: str) -> Book:
        book = self._get_book(isbn)
        if book.borrowed:
            raise ValueError("This book is already borrowed.")
        book.borrowed = True
        self.save()
        return book

    def return_book(self, isbn: str) -> Book:
        book = self._get_book(isbn)
        if not book.borrowed:
            raise ValueError("This book is not currently borrowed.")
        book.borrowed = False
        self.save()
        return book

    def list_books(self, available_only: bool = False) -> list[Book]:
        books = sorted(self.books.values(), key=lambda item: item.title.casefold())
        return [book for book in books if not book.borrowed] if available_only else books

    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        payload = [asdict(book) for book in self.books.values()]
        self.data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            records = json.loads(self.data_file.read_text(encoding="utf-8"))
            if not isinstance(records, list):
                raise ValueError("Library data must be a JSON list.")
            loaded: dict[str, Book] = {}
            for record in records:
                book = Book(**record)
                if not book.title.strip() or not book.author.strip() or not book.isbn.strip():
                    raise ValueError("Library data contains an empty required field.")
                if book.isbn in loaded:
                    raise ValueError("Library data contains duplicate ISBNs.")
                loaded[book.isbn] = book
            self.books = loaded
        except (json.JSONDecodeError, TypeError, KeyError) as exc:
            raise ValueError(f"Could not read library data: {exc}") from exc

    def _get_book(self, isbn: str) -> Book:
        try:
            return self.books[isbn.strip()]
        except KeyError as exc:
            raise ValueError("No book found with that ISBN.") from exc


def display_books(books: list[Book]) -> None:
    if not books:
        print("No matching books found.")
        return
    for book in books:
        status = "Borrowed" if book.borrowed else "Available"
        print(f"{book.title} — {book.author} | ISBN: {book.isbn} | {status}")


def run() -> None:
    library = Library()
    actions = {
        "1": "Add book",
        "2": "List all books",
        "3": "Search books",
        "4": "Borrow book",
        "5": "Return book",
        "6": "List available books",
        "0": "Exit",
    }
    while True:
        print("\n=== LIBRARY MANAGER ===")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                library.add_book(input("Title: "), input("Author: "), input("ISBN: "))
                print("Book added.")
            elif choice == "2":
                display_books(library.list_books())
            elif choice == "3":
                display_books(library.search(input("Search title, author, or ISBN: ")))
            elif choice == "4":
                library.borrow(input("ISBN to borrow: "))
                print("Book borrowed.")
            elif choice == "5":
                library.return_book(input("ISBN to return: "))
                print("Book returned.")
            elif choice == "6":
                display_books(library.list_books(available_only=True))
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Choose a listed option.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run()
