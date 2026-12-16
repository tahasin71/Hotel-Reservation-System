from datetime import datetime

class Reservation:
    def __init__(
        self,
        reservation_id,
        guest_id,
        room_number,
        check_in_date,
        check_out_date,
        nightly_rate
    ):
        self.reservation_id = reservation_id
        self.guest_id = guest_id
        self.room_number = room_number
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.nightly_rate = nightly_rate
        self.status = "Booked"
        
    def cancel(self):
        self.status = "Cancelled"

    def check_in(self):
        if self.status == "Booked":
            self.status = "Checked In"

    def check_out(self):
        if self.status == "Checked In":
            self.status = "Checked Out"