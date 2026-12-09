
# Department Book Exchange
# Phase 2: OOP - Handover Confirmation

class Handover:

    # Constructor
    def __init__(self, request_id, book):
        self.request_id = request_id
        self.book = book
        self.owner_confirmed = False
        self.requester_confirmed = False

    # Owner confirmation
    def confirm_by_owner(self):

        if self.book.status != "Requested":
            print("Handover is not available!")
            return

        if self.owner_confirmed:
            print("Owner has already confirmed!")
            return

        self.owner_confirmed = True
        print("Owner confirmation successful!")

        self.check_completion()

    # Requester confirmation
    def confirm_by_requester(self):

        if self.book.status != "Requested":
            print("Handover is not available!")
            return

        if self.requester_confirmed:
            print("Requester has already confirmed!")
            return

        self.requester_confirmed = True
        print("Requester confirmation successful!")

        self.check_completion()

    # Check handover completion
    def check_completion(self):

        if self.owner_confirmed and self.requester_confirmed:

            self.book.mark_closed()

            print("\nHandover completed successfully!")
            print("Book status: Closed")

        else:
            print("\nWaiting for the other person's confirmation.")

    # View handover status
    def view_status(self):

        print("\n----- HANDOVER STATUS -----")
        print("Request ID:", self.request_id)
        print("Book:", self.book.book_name)
        print("Owner Confirmed:", self.owner_confirmed)
        print("Requester Confirmed:", self.requester_confirmed)
        print("Book Status:", self.book.status)

    # Check completion status
    def is_completed(self):

        return self.owner_confirmed and self.requester_confirmed
