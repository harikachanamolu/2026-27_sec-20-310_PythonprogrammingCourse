
# Library Management System using OOP

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__available = True

    def issue_book(self):
        if self.__available:
            self.__available = False
            print(self.title, "issued successfully")
        else:
            print(self.title, "is not available")

    def return_book(self):
        if not self.__available:
            self.__available = True
            print(self.title, "returned successfully")
        else:
            print(self.title, "was not issued")

    def display(self):
        status = "Available" if self.__available else "Issued"
        print(self.book_id, self.title, self.author, status)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            book.display()


# Creating library object
library = Library()

# Adding books
b1 = Book(101, "Python", "Guido")
b2 = Book(102, "Java", "James")

library.add_book(b1)
library.add_book(b2)

# Displaying books
library.display_books()

# Issuing a book
b1.issue_book()

# Returning a book
b1.return_book()

# Displaying updated details
library.display_books()
