class Guest:
    def __init__(self, guest_id, name, email, phone):
        self.guest_id = guest_id
        self.name = name
        self.email = email
        self.phone = phone

    def display_details(self):
        print("Guest ID:", self.guest_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)

    def update_email(self, new_email):
        self.email = new_email

    def update_phone(self, new_phone):
        self.phone = new_phone

    def to_dict(self):
        return {
            "guest_id": self.guest_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }
