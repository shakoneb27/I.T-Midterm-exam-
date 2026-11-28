# Book manager - a simple console program
# Classes: Book, EBook (child of Book), BookManager
# Books are saved in the file books.txt

FILE_NAME = "books.txt"


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def describe(self):
        return self.title + " by " + self.author + " (" + str(self.year) + ")"

    def to_line(self):
        # one line in the file: book|title|author|year
        return "book|" + self.title + "|" + self.author + "|" + str(self.year)


class EBook(Book):
    def __init__(self, title, author, year, size):
        super().__init__(title, author, year)
        self.size = size

    def describe(self):
        return super().describe() + " [E-book, " + str(self.size) + " MB]"

    def to_line(self):
        # one line in the file: ebook|title|author|year|size
        return ("ebook|" + self.title + "|" + self.author + "|"
                + str(self.year) + "|" + str(self.size))


class BookManager:
    def __init__(self):
        self.books = []
        self.load()

    def load(self):
        # read the books from the file, if the file exists
        try:
            file = open(FILE_NAME, "r", encoding="utf-8")
        except FileNotFoundError:
            return
        for line in file:
            parts = line.strip().split("|")
            try:
                if parts[0] == "book" and len(parts) == 4:
                    self.books.append(Book(parts[1], parts[2], int(parts[3])))
                elif parts[0] == "ebook" and len(parts) == 5:
                    self.books.append(EBook(parts[1], parts[2], int(parts[3]), float(parts[4])))
            except ValueError:
                pass  # skip a broken line
        file.close()

    def save(self):
        # write all the books to the file
        file = open(FILE_NAME, "w", encoding="utf-8")
        for book in self.books:
            file.write(book.to_line() + "\n")
        file.close()

    def add_book(self, book):
        self.books.append(book)
        self.save()

    def search(self, text):
        # return the books that contain the text in the title
        found = []
        for book in self.books:
            if text.lower() in book.title.lower():
                found.append(book)
        return found

    def delete_book(self, book):
        self.books.remove(book)
        self.save()


def ask_text(question):
    # ask until the user types something (not empty, no | sign)
    while True:
        text = input(question).strip()
        if text == "" or "|" in text:
            print("Please type a text without the | sign.")
        else:
            return text


def ask_year():
    while True:
        text = input("Year: ").strip()
        if text.isdigit() and 1000 <= int(text) <= 2100:
            return int(text)
        print("Year must be a number between 1000 and 2100.")


def ask_size():
    while True:
        text = input("Size in MB: ").strip()
        try:
            size = float(text)
            if size > 0:
                return size
        except ValueError:
            pass
        print("Size must be a positive number.")


def add_menu(manager):
    title = ask_text("Title: ")
    author = ask_text("Author: ")
    year = ask_year()
    answer = input("Is it an e-book? (y/n): ").strip().lower()
    if answer == "y":
        size = ask_size()
        book = EBook(title, author, year, size)
    else:
        book = Book(title, author, year)
    manager.add_book(book)
    print("Book added.")


def show_books(books):
    if len(books) == 0:
        print("No books found.")
        return
    number = 1
    for book in books:
        print(str(number) + ". " + book.describe())
        number = number + 1


def search_menu(manager):
    text = input("Title to search: ").strip()
    show_books(manager.search(text))


def delete_menu(manager):
    text = input("Part of the title to delete: ").strip()
    found = manager.search(text)
    if len(found) == 0:
        print("No books found.")
        return
    show_books(found)
    while True:
        answer = input("Number to delete (0 = cancel): ").strip()
        if answer == "0":
            print("Cancelled.")
            return
        if answer.isdigit() and 1 <= int(answer) <= len(found):
            book = found[int(answer) - 1]
            manager.delete_book(book)
            print("Book deleted.")
            return
        print("Wrong number, try again.")


def main():
    manager = BookManager()
    while True:
        print()
        print("===== BOOK MANAGER =====")
        print("1. Add book")
        print("2. Show all books")
        print("3. Search by title")
        print("4. Delete book")
        print("0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_menu(manager)
        elif choice == "2":
            show_books(manager.books)
        elif choice == "3":
            search_menu(manager)
        elif choice == "4":
            delete_menu(manager)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Wrong choice.")


main()
