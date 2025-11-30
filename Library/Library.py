import pickle
import os


class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @property
    def year(self):
        return self._year

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.year}")


class BookManager:
    def __init__(self, filename="books.pickle"):
        self.filename = filename
        self.books = []
        self.load_books()

    def save_books(self):
        with open(self.filename, "wb") as f:
            pickle.dump(self.books, f)

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "rb") as f:
                self.books = pickle.load(f)
        else:
            self.books = []

    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print("Book was added successfully")

    def show_all_books(self):
        if not self.books:
            print("The book list is empty")
            return
        print("Book list:")
        for book in self.books:
            book.display_info()

    def find_book_by_title(self, title):
        found_books = [book for book in self.books if book.title.lower() == title.lower()]
        if not found_books:
            print("Book not found ")
        else:
            print("Book(s) found ")
            for book in found_books:
                book.display_info()


def main():
    manager = BookManager()

    while True:
        print("\n1. Add a new book")
        print("2. View all books")
        print("3. Search for a book by title")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_book_ui(manager)
        elif choice == "2":
            manager.show_all_books()
        elif choice == "3":
            search_book_ui(manager)
        elif choice == "4":
            break
        else:
            print("Invalid choice, please try again ")


def add_book_ui(manager):
    title = input("Enter the book title: ").strip()
    author = input("Enter the author: ").strip()

    while True:
        try:
            year = int(input("Enter the publication year: ").strip())
            if year <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid year ")

    new_book = Book(title, author, year)
    manager.add_book(new_book)


def search_book_ui(manager):
    title = input("Enter the title of the book to search for: ").strip()
    manager.find_book_by_title(title)


if __name__ == "__main__":
    main()
