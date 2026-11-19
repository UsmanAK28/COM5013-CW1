from contact import contact

class contactslist:

    def __init__(self):
        self.contacts = []

    def add_contact(self, name: str, phone: str, email: str, org: str) -> None: 
        self.contacts.append(contact(name, phone, email, org))

    def search_by_name(self, name: str):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return None
    

    