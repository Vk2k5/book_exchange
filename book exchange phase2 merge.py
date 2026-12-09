import sys


class Student:
    def __init__(self, student_id: str, name: str):
        self.student_id = student_id
        self.name = name

    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Book:
    def __init__(self, book_id: str, book_name: str, owner: Student, status: str = "Available"):
        self.book_id = book_id
        self.book_name = book_name
        self.owner = owner          # Composition: Book has a Student as its owner
        self.status = status

    def mark_requested(self):
        self.status = "Requested"

    def mark_closed(self):
        self.status = "Closed"

    def is_available(self) -> bool:
        return self.status == "Available"


class ExchangeRequest:
    def __init__(
        self,
        request_id: str,
        book: Book,
        requester: Student,
        owner_confirmed: bool = False,
        requester_confirmed: bool = False,
    ):
        self.request_id = request_id
        self.book = book                # Composition: Request references a Book object
        self.requester = requester      # Composition: Request references a Student object
        self.owner_confirmed = owner_confirmed
        self.requester_confirmed = requester_confirmed

    def confirm_by_owner(self) -> bool:
        if self.owner_confirmed:
            return False
        self.owner_confirmed = True
        self._check_completion()
        return True

    def confirm_by_requester(self) -> bool:
        if self.requester_confirmed:
            return False
        self.requester_confirmed = True
        self._check_completion()
        return True

    def _check_completion(self):
        if self.owner_confirmed and self.requester_confirmed:
            self.book.mark_closed()

    def is_completed(self) -> bool:
        return self.owner_confirmed and self.requester_confirmed


class BookExchangeSystem:
    def __init__(self):
        # Composition: System manages collections of Student, Book, and ExchangeRequest objects
        self.students: dict[str, Student] = {}
        self.listings: dict[str, Book] = {}
        self.requests: dict[str, ExchangeRequest] = {}
        self._load_sample_data()

    def _load_sample_data(self):
        sample_students = {
            "S101": "Rahul",
            "S102": "Priya",
            "S103": "Anita",
            "S104": "Kiran",
            "S105": "Arjun",
            "S106": "Meera",
            "S107": "Rohan",
            "S108": "Sneha",
            "S109": "Vikram",
            "S110": "Neha",
        }
        for sid, name in sample_students.items():
            self.students[sid] = Student(sid, name)

        sample_listings = [
            ("B01", "Introduction to Algorithms", "S101", "Closed"),
            ("B02", "Clean Code", "S102", "Requested"),
            ("B03", "Python Programming", "S103", "Requested"),
            ("B04", "Database Management Systems", "S104", "Requested"),
            ("B05", "Operating System Concepts", "S105", "Requested"),
        ]
        for bid, bname, owner_id, status in sample_listings:
            self.listings[bid] = Book(bid, bname, self.students[owner_id], status)

        sample_requests = [
            ("R01", "B02", "S106", True, False),
            ("R02", "B04", "S107", False, False),
            ("R03", "B01", "S108", True, True),
            ("R04", "B03", "S109", False, True),
            ("R05", "B05", "S110", False, False),
        ]
        for rid, bid, req_id, owner_conf, req_conf in sample_requests:
            self.requests[rid] = ExchangeRequest(
                rid, self.listings[bid], self.students[req_id], owner_conf, req_conf
            )

    def add_book(self):
        book_name = input("Enter Book Name: ").strip()
        student_id = input("Enter Student ID: ").strip().upper()

        if student_id not in self.students:
            print("Invalid Student ID!")
            return

        book_id = "B" + str(len(self.listings) + 1).zfill(2)
        owner = self.students[student_id]
        self.listings[book_id] = Book(book_id, book_name, owner, "Available")

        print("Book added successfully!")
        print("Book ID:", book_id)

    def view_books(self):
        print("\n----- ALL BOOKS -----")
        for book in self.listings.values():
            print("--------------------")
            print("Book ID:", book.book_id)
            print("Book Name:", book.book_name)
            print("Student ID:", book.owner.student_id)
            print("Status:", book.status)

    def request_book(self):
        print("\n--- Request a Book ---")
        print("\n--- Available Books ---")

        available_books = [b for b in self.listings.values() if b.is_available()]
        for book in available_books:
            print("Book ID:", book.book_id)
            print("Book Name:", book.book_name)
            print("Owner ID:", book.owner.student_id)

        student_id = input("\nEnter your Student ID: ").strip().upper()
        if student_id not in self.students:
            print("Invalid Student ID!")
            return

        book_id = input("Enter Book ID: ").strip().upper()
        if book_id not in self.listings:
            print("Book ID not found!")
            return

        book = self.listings[book_id]
        if not book.is_available():
            print("Book is not available!")
            return

        if book.owner.student_id == student_id:
            print("You cannot request your own book!")
            return

        request_id = "R" + str(len(self.requests) + 1).zfill(2)
        requester = self.students[student_id]

        self.requests[request_id] = ExchangeRequest(request_id, book, requester)
        book.mark_requested()

        print("\nBook requested successfully!")
        print("Student:", requester.name)
        print("Book:", book.book_name)
        print("Request ID:", request_id)
        print("Status:", book.status)

    def view_requests(self):
        print("\n----- REQUEST LOG -----")
        if not self.requests:
            print("No requests have been made.")
            return

        for req in self.requests.values():
            print("--------------------")
            print("Request ID:", req.request_id)
            print("Student:", req.requester.name)
            print("Student ID:", req.requester.student_id)
            print("Book:", req.book.book_name)
            print("Book ID:", req.book.book_id)
            print("Owner ID:", req.book.owner.student_id)
            print("Owner Confirmed:", req.owner_confirmed)
            print("Requester Confirmed:", req.requester_confirmed)

    def confirm_handover(self):
        print("\n===== CONFIRM HANDOVER =====")
        request_id = input("Enter Request ID: ").strip().upper()

        if request_id not in self.requests:
            print("Request not found!")
            return

        selected_request = self.requests[request_id]
        book = selected_request.book

        if book.status != "Requested":
            print("Handover is allowed only for requested books.")
            return

        print("\nBook:", book.book_name)
        print("Owner:", book.owner.name)
        print("Requester:", selected_request.requester.name)

        print("\n1. Book Owner")
        print("2. Book Requester")

        choice = input("Who is confirming the handover? ").strip()

        match choice:
            case "1":
                if selected_request.confirm_by_owner():
                    print("Owner confirmation successful!")
                else:
                    print("Owner has already confirmed!")
            case "2":
                if selected_request.confirm_by_requester():
                    print("Requester confirmation successful!")
                else:
                    print("Requester has already confirmed!")
            case _:
                print("Invalid choice!")
                return

        if selected_request.is_completed():
            print("\nHandover completed successfully!")
            print("Book listing is now CLOSED.")
        else:
            print("\nWaiting for the other person's confirmation.")

        print("\nOwner confirmed:", selected_request.owner_confirmed)
        print("Requester confirmed:", selected_request.requester_confirmed)
        print("Book status:", book.status)

    def run(self):
        while True:
            print("\n===== BOOK EXCHANGE SYSTEM =====")
            print("1. Add Book")
            print("2. Request a Book")
            print("3. View Existing Listings")
            print("4. View Existing Requests")
            print("5. Handover Confirmation")
            print("0. Exit")

            choice = input("Enter your choice: ").strip()

            match choice:
                case "1":
                    self.add_book()
                case "2":
                    self.request_book()
                case "3":
                    self.view_books()
                case "4":
                    self.view_requests()
                case "5":
                    self.confirm_handover()
                case "0":
                    print("Thank you for using Book Exchange System!")
                    sys.exit(0)
                case _:
                    print("Invalid choice!")


if __name__ == "__main__":
    system = BookExchangeSystem()
    system.run()
