import sys


class Book:
    def __init__(self, book_id, book_name, possessed_by, status="Available"):
        self.book_id = book_id
        self.book_name = book_name
        self.possessed_by = possessed_by
        self._status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value


class ExchangeRequest:
    def __init__(
        self,
        request_id,
        book,
        requester_id,
        owner_confirmed=False,
        requester_confirmed=False,
    ):
        self.request_id = request_id
        self.book = book
        self.requester_id = requester_id
        self.handover_status = {
            "owner_confirmed": owner_confirmed,
            "requester_confirmed": requester_confirmed,
        }


class BookExchangeSystem:
    def __init__(self):
        self.listings = {
            "B01": Book("B01", "Introduction to Algorithms", "S101", "Available"),
            "B02": Book("B02", "Clean Code", "S102", "Requested"),
        }

        self.requests = {
            "R01": ExchangeRequest(
                "R01",
                self.listings["B02"],
                "S103",
                owner_confirmed=True,
                requester_confirmed=False,
            )
        }

    def book_listing(self):
        pass

    def request_book(self):
        pass

    def handover_confirmation(self):
        pass


system = BookExchangeSystem()

choice = int(input("Welcome to Book Exchange System choose an option to continue\n1. Book Listing\n2. Request a Book\n3. Handover Confirmation\n0. Exit\n"))

while choice != 0:
    match choice:
        case 1:
            system.book_listing()
        case 2:
            system.request_book()
        case 3:
            system.handover_confirmation()
        case _:
            print("Invalid option")
            
    choice = int(input("\nWelcome to Book Exchange System choose an option to continue\n1. Book Listing\n2. Request a Book\n3. Handover Confirmation\n0. Exit\n"))

sys.exit(0)