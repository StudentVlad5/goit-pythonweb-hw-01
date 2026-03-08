from .interfaces import LibraryInterface
from .models import Book


class LibraryManager:
    def __init__(self, library: LibraryInterface):
        self.library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        new_book = Book(title, author, year)
        self.library.add_book(new_book)

    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)

    def get_books(self):
        return self.library.get_all_books()
