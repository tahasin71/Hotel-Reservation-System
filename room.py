class Room:
    def __init__(self, room_number, room_type, price_per_night):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.maintenance_status = "Available"

    def display_details(self):
        print("Room Number:", self.room_number)
        print("Room Type:", self.room_type)
        print("Price Per Night:", self.price_per_night, "EUR")

    def update_price(self, new_price):
        self.price_per_night = new_price

    def set_maintenance_status(self, status):
        self.maintenance_status = status

    def to_dict(self):
        return {
            "room_number": self.room_number,
            "room_type": self.room_type,
            "price_per_night": self.price_per_night,
            "maintenance_status": self.maintenance_status
        }
