import logging
from .src.storage import Library
from .src.service import LibraryManager

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def main():
    library = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter title: ").strip()
                author = input("Enter author: ").strip()
                year = input("Enter year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                books = manager.get_books()
                if not books:
                    logger.info("Бібліотека порожня.")
                for book in books:
                    logger.info(book)
            case "exit":
                break
            case _:
                logger.error("Invalid command.")


if __name__ == "__main__":
    main()
