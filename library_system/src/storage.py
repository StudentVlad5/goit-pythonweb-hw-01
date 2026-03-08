import logging
from typing import List
from .interfaces import LibraryInterface
from .models import Book

logger = logging.getLogger(__name__)


class Library(LibraryInterface):
    def __init__(self) -> None:
        self.books: List[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)
        logger.info(f"Книгу '{book.title}' додано до бібліотеки.")

    def remove_book(self, title: str) -> None:
        original_count = len(self.books)
        self.books = [b for b in self.books if b.title.lower() != title.lower()]
        if len(self.books) < original_count:
            logger.info(f"Книгу '{title}' видалено.")
        else:
            logger.warning(f"Книгу '{title}' не знайдено.")

    def get_all_books(self) -> List[Book]:
        return self.books
