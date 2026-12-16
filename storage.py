import csv
import os

from guest import Guest
from room import Room
from reservation import Reservation


DATA_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data"
)


def save_data(hotel):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    # Save guests
    with open(
        os.path.join(DATA_FOLDER, "guests.csv"),
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["guest_id", "name", "email", "phone"]
        )

        writer.writeheader()

        for guest in hotel.guests:
            writer.writerow({
                "guest_id": guest.guest_id,
                "name": guest.name,
                "email": guest.email,
                "phone": guest.phone
            })

    # Save rooms
    with open(
        os.path.join(DATA_FOLDER, "rooms.csv"),
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "room_number",
                "room_type",
                "price_per_night",
                "maintenance_status"
            ]
        )

        writer.writeheader()

        for room in hotel.rooms:
            writer.writerow({
                "room_number": room.room_number,
                "room_type": room.room_type,
                "price_per_night": room.price_per_night,
                "maintenance_status": room.maintenance_status
            })

    # Save reservations
    with open(
        os.path.join(DATA_FOLDER, "reservations.csv"),
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "reservation_id",
                "guest_id",
                "room_number",
                "check_in_date",
                "check_out_date",
                "nightly_rate",
                "status"
            ]
        )

        writer.writeheader()

        for reservation in hotel.reservations:
            writer.writerow({
                "reservation_id": reservation.reservation_id,
                "guest_id": reservation.guest_id,
                "room_number": reservation.room_number,
                "check_in_date": reservation.check_in_date,
                "check_out_date": reservation.check_out_date,
                "nightly_rate": reservation.nightly_rate,
                "status": reservation.status
            })

    print("Hotel data saved successfully!")


def load_data(hotel):

    guests_file = os.path.join(DATA_FOLDER, "guests.csv")
    rooms_file = os.path.join(DATA_FOLDER, "rooms.csv")
    reservations_file = os.path.join(
        DATA_FOLDER, "reservations.csv"
    )

    # Load guests
    if os.path.exists(guests_file):
        with open(guests_file, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                guest = Guest(
                    int(row["guest_id"]),
                    row["name"],
                    row["email"],
                    row["phone"]
                )

                hotel.guests.append(guest)

    # Load rooms
    if os.path.exists(rooms_file):
        with open(rooms_file, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                room = Room(
                    int(row["room_number"]),
                    row["room_type"],
                    float(row["price_per_night"])
                )

                room.maintenance_status = row[
                    "maintenance_status"
                ]

                hotel.rooms.append(room)

    # Load reservations
    if os.path.exists(reservations_file):
        with open(
            reservations_file, "r", encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                reservation = Reservation(
                    int(row["reservation_id"]),
                    int(row["guest_id"]),
                    int(row["room_number"]),
                    row["check_in_date"],
                    row["check_out_date"],
                    float(row["nightly_rate"])
                )

                reservation.status = row["status"]

                hotel.reservations.append(reservation)

    print("Hotel data loaded successfully!")