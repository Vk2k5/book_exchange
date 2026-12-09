# Department Book Exchange
# OOP: Add & View Books


# Class 1: Book
class Book:

    def __init__(self, book_id, book_name, author,
                 student_id, department):

        self.book_id = book_id
        self.book_name = book_name
        self.author = author
        self.student_id = student_id
        self.department = department
        self.status = "Available"


# Class 2: BookManager
class BookManager:

    def __init__(self):
        self.books = []

    # Add a new book
    def add_book(self):

        print("\n----- ADD NEW BOOK -----")

        book_id = int(input("Enter Book ID: "))

        # Check duplicate Book ID
        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists!")
                return

        book_name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        student_id = int(input("Enter Student ID: "))
        department = input("Enter Department: ")

        # Create Book object
        new_book = Book(book_id, book_name, author,
                        student_id, department)

        # Store Book object in list
        self.books.append(new_book)

        print("\nBook added successfully!")
        print("Book Status:", new_book.status)

    # View all books
    def view_books(self):

        print("\n----- ALL BOOKS -----")

        if len(self.books) == 0:
            print("No books available.")
            return

        for book in self.books:

            print("--------------------------------")
            print("Book ID     :", book.book_id)
            print("Book Name   :", book.book_name)
            print("Author      :", book.author)
            print("Student ID  :", book.student_id)
            print("Department  :", book.department)
            print("Status      :", book.status)


# Main Program

manager = BookManager()

while True:

    print("\n===== DEPARTMENT BOOK EXCHANGE =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_book()

    elif choice == "2":
        manager.view_books()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")