import sys


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Book:
    def __init__(self, book_id, book_name, owner, status="Available"):
        self.book_id = book_id
        self.book_name = book_name
        self.owner = owner
        self._status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def mark_requested(self):
        self._status = "Requested"

    def mark_closed(self):
        self._status = "Closed"

    def is_available(self):
        return self._status == "Available"


class ExchangeRequest:
    def __init__(
        self,
        request_id,
        book,
        requester,
        owner_confirmed=False,
        requester_confirmed=False,
    ):
        self.request_id = request_id
        self.book = book
        self.requester = requester
        self.handover_status = {
            "owner_confirmed": owner_confirmed,
            "requester_confirmed": requester_confirmed,
        }

    @property
    def owner_confirmed(self):
        return self.handover_status["owner_confirmed"]

    @property
    def requester_confirmed(self):
        return self.handover_status["requester_confirmed"]

    def confirm_by_owner(self):
        if self.book.status != "Requested" or self.owner_confirmed:
            return False
        self.handover_status["owner_confirmed"] = True
        self._check_completion()
        return True

    def confirm_by_requester(self):
        if self.book.status != "Requested" or self.requester_confirmed:
            return False
        self.handover_status["requester_confirmed"] = True
        self._check_completion()
        return True

    def _check_completion(self):
        if self.is_completed():
            self.book.mark_closed()

    def is_completed(self):
        return self.owner_confirmed and self.requester_confirmed


class BookExchangeSystem:
    def __init__(self):
        self.students = {}
        self.listings = {}
        self.requests = {}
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

        sample_listings = {
            "B01": {
                "book_name": "Introduction to Algorithms",
                "possessed_by": "S101",
                "status": "Closed",
            },
            "B02": {
                "book_name": "Clean Code",
                "possessed_by": "S102",
                "status": "Requested",
            },
            "B03": {
                "book_name": "Python Programming",
                "possessed_by": "S103",
                "status": "Requested",
            },
            "B04": {
                "book_name": "Database Management Systems",
                "possessed_by": "S104",
                "status": "Requested",
            },
            "B05": {
                "book_name": "Operating System Concepts",
                "possessed_by": "S105",
                "status": "Requested",
            },
        }
        for bid, data in sample_listings.items():
            self.listings[bid] = Book(
                bid,
                data["book_name"],
                self.students[data["possessed_by"]],
                data["status"],
            )

        sample_requests = {
            "R01": {
                "book_id": "B02",
                "requester_id": "S106",
                "handover_status": {
                    "owner_confirmed": True,
                    "requester_confirmed": False,
                },
            },
            "R02": {
                "book_id": "B04",
                "requester_id": "S107",
                "handover_status": {
                    "owner_confirmed": False,
                    "requester_confirmed": False,
                },
            },
            "R03": {
                "book_id": "B01",
                "requester_id": "S108",
                "handover_status": {
                    "owner_confirmed": True,
                    "requester_confirmed": True,
                },
            },
            "R04": {
                "book_id": "B03",
                "requester_id": "S109",
                "handover_status": {
                    "owner_confirmed": False,
                    "requester_confirmed": True,
                },
            },
            "R05": {
                "book_id": "B05",
                "requester_id": "S110",
                "handover_status": {
                    "owner_confirmed": False,
                    "requester_confirmed": False,
                },
            },
        }
        for rid, data in sample_requests.items():
            self.requests[rid] = ExchangeRequest(
                rid,
                self.listings[data["book_id"]],
                self.students[data["requester_id"]],
                data["handover_status"]["owner_confirmed"],
                data["handover_status"]["requester_confirmed"],
            )

    def add_book(self):
        print("\n----- ADD NEW BOOK -----")
        book_name = input("Enter Book Name: ").strip()
        student_id = input("Enter Student ID: ").strip().upper()

        if student_id not in self.students:
            print("Invalid Student ID!")
            return

        book_id = "B" + str(len(self.listings) + 1).zfill(2)
        owner = self.students[student_id]
        new_book = Book(book_id, book_name, owner, "Available")
        self.listings[book_id] = new_book

        print("Book added successfully!")
        print("Book ID:", book_id)
        print("Status:", new_book.status)

    def view_books(self):
        print("\n----- ALL BOOKS -----")
        if not self.listings:
            print("No books available.")
            return

        for book in self.listings.values():
            print("--------------------")
            print("Book ID     :", book.book_id)
            print("Book Name   :", book.book_name)
            print("Owner       :", book.owner.name)
            print("Student ID  :", book.owner.student_id)
            print("Status      :", book.status)

    def request_book(self):
        print("\n--- Available Books ---")
        available_books = [b for b in self.listings.values() if b.is_available()]
        if not available_books:
            print("No books currently available.")
            return

        for book in available_books:
            print(f"{book.book_id}: {book.book_name} (Owner: {book.owner.student_id})")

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
        print("Request ID:", request_id)
        print("Student:", requester.name)
        print("Book:", book.book_name)
        print("Status:", book.status)

    def view_requests(self):
        print("\n----- REQUEST LOG -----")
        if not self.requests:
            print("No requests have been made.")
            return

        for req in self.requests.values():
            print("--------------------")
            print("Request ID          :", req.request_id)
            print("Book                :", f"{req.book.book_name} ({req.book.book_id})")
            print("Owner               :", f"{req.book.owner.name} ({req.book.owner.student_id})")
            print("Requester           :", f"{req.requester.name} ({req.requester.student_id})")
            print("Owner Confirmed     :", req.owner_confirmed)
            print("Requester Confirmed :", req.requester_confirmed)
            print("Book Status         :", req.book.status)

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


system = BookExchangeSystem()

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
            system.add_book()
        case "2":
            system.request_book()
        case "3":
            system.view_books()
        case "4":
            system.view_requests()
        case "5":
            system.confirm_handover()
        case "0":
            print("Thank you for using Book Exchange System!")
            sys.exit(0)
        case _:
            print("Invalid choice!")