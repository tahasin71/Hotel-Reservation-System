from hotel import Hotel
from guest import Guest
from room import Room
from storage import save_data, load_data


def main():

    hotel = Hotel("Berlin Hotel")

    load_data(hotel)

    while True:

        print("\n================================")
        print(" WELCOME TO BERLIN HOTEL")
        print("================================")
        print("1. Register Guest")
        print("2. View all Guests")
        print("3. Add Room")
        print("4. View Rooms")
        print("5. Find Available Rooms")
        print("6. Make Reservation")
        print("7. View Reservations")
        print("8. Cancel Reservation")
        print("9. Save Changes")
        print("0. Exit the system")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            guest_id = int(input("Guest ID: "))
            name = input("Guest Name: ")
            email = input("Email: ")
            phone = input("Phone: ")

            guest = Guest(
                guest_id,
                name,
                email,
                phone
            )

            hotel.register_guest(guest)

        elif choice == "2":

            hotel.view_guests()

        elif choice == "3":

            room_number = int(input("Room Number: "))
            room_type = input("Room Type: ")
            price = float(input("Price per Night: "))

            room = Room(
                room_number,
                room_type,
                price
            )

            hotel.add_room(room)

        elif choice == "4":

            hotel.view_rooms()

        elif choice == "5":

            check_in = input("Check-in Date (YYYY-MM-DD): ")
            check_out = input("Check-out Date (YYYY-MM-DD): ")

            available_rooms = hotel.find_available_rooms(
                check_in,
                check_out
            )

            print("\nAvailable Rooms:")

            for room in available_rooms:
                room.display_details()

        elif choice == "6":

            reservation_id = int(
                input("Reservation ID: ")
            )

            guest_id = int(input("Guest ID: "))
            room_number = int(input("Room Number: "))

            check_in = input(
                "Check-in Date (YYYY-MM-DD): "
            )

            check_out = input(
                "Check-out Date (YYYY-MM-DD): "
            )

            hotel.make_reservation(
                reservation_id,
                guest_id,
                room_number,
                check_in,
                check_out
            )

        elif choice == "7":

            hotel.view_reservations()

        elif choice == "8":

            reservation_id = int(
                input("Reservation ID to Cancel: ")
            )

            hotel.cancel_reservation(reservation_id)

        elif choice == "9":

            save_data(hotel)

        elif choice == "0":

            save_data(hotel)
            print("Thanks for using the Berlin Hotel system. See you next time!")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()