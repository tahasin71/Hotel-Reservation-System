from datetime import datetime
from guest import Guest
from room import Room
from reservation import Reservation


class Hotel:
    def __init__(self, hotel_name):
        self.hotel_name = hotel_name
        self.guests = []
        self.rooms = []
        self.reservations = []

    def register_guest(self, guest):
        self.guests.append(guest)
        print("Guest registered successfully!")

    def view_guests(self):
        if not self.guests:
            print("No guests registered yet.")
        else:
            for guest in self.guests:
                guest.display_details()
                print("--------------------")

    def search_guest(self, guest_id):
        for guest in self.guests:
            if guest.guest_id == guest_id:
                return guest

        return None

    def view_rooms(self):
        if not self.rooms:
            print("No rooms available in the system.")
        else:
            for room in self.rooms:
                room.display_details()
                print("--------------------")

    def add_room(self, room):
        self.rooms.append(room)
        print("Room added successfully!")

    def find_available_rooms(self, check_in_date, check_out_date):
        """Find rooms that can be booked for the requested dates."""
        check_in = datetime.strptime(check_in_date, "%Y-%m-%d")
        check_out = datetime.strptime(check_out_date, "%Y-%m-%d")

        if check_out <= check_in:
            print("Invalid booking dates.")
            return []

        available_rooms = []

        # Check each room before adding it to the list.

        for room in self.rooms:
            if room.maintenance_status != "Available":
                continue

            is_booked = False

            for reservation in self.reservations:
                if reservation.room_number != room.room_number:
                    continue

                if reservation.status == "Cancelled":
                    continue

                existing_start = datetime.strptime(
                    reservation.check_in_date, "%Y-%m-%d"
                )
                existing_end = datetime.strptime(
                    reservation.check_out_date, "%Y-%m-%d"
                )

                if check_in < existing_end and check_out > existing_start:
                    is_booked = True
                    break

            if not is_booked:
                available_rooms.append(room)

        return available_rooms

    def make_reservation(self, reservation_id, guest_id,
                         room_number, check_in_date, check_out_date):
        
        guest = self.search_guest(guest_id)

        if guest is None:
            print("Guest not found.")
            return

        selected_room = None

        for room in self.rooms:
            if room.room_number == room_number:
                selected_room = room
                break

        if selected_room is None:
            print("Room not found.")
            return

        available_rooms = self.find_available_rooms(
            check_in_date, check_out_date
        )

        if selected_room not in available_rooms:
            print("Sorry, this room is not available for these dates.")
            return

        new_reservation = Reservation(
            reservation_id,
            guest_id,
            room_number,
            check_in_date,
            check_out_date,
            selected_room.price_per_night
        )

    
        self.reservations.append(new_reservation)

        print("Reservation created successfully!")
        return new_reservation
        for reservation in self.reservations:
            if reservation.reservation_id == reservation_id:
                print("Reservation ID already exists.")
                return None
   
    def view_reservations(self):
        if not self.reservations:
            print("No reservations found.")
            return

        print("\n--- HOTEL RESERVATIONS ---")

        for reservation in self.reservations:
            print("Reservation ID:", reservation.reservation_id)
            print("Guest ID:", reservation.guest_id)
            print("Room Number:", reservation.room_number)
            print("Check-in:", reservation.check_in_date)
            print("Check-out:", reservation.check_out_date)
            print("Status:", reservation.status)
            print("--------------------")

    def cancel_reservation(self, reservation_id):
        for reservation in self.reservations:
            if reservation.reservation_id == reservation_id:

                if reservation.status == "Cancelled":
                    print("Reservation is already cancelled.")
                    return

                reservation.cancel()
                print("Reservation cancelled successfully!")
                return

        print("Reservation not found.")