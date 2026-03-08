class Book:
    def __init__(self, title: str, author: str, year: str):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Year: {self.year}"
