# creating ccontact details

class ContactS:

    def __init__(self, name: str, phone: str, email: str, org: str):
        self.name = name
        self.phone = phone
        self.email = email
        self.org = org

    def __repr__(self):
        return f"Contact({self.name!r}, {self.phone!r}, {self.email!r}, {self.org!r})"
    