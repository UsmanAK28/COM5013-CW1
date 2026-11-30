from contact import Contact
#making contacts list and search functions

class contactslist:

    def __init__(self):
        self.contacts = []
        self.phone_no = {}

    def add_contact(self, name: str, phone: str, email: str, org: str) -> None: 
        new_contact = Contact(name, phone, email, org)
        self.contacts.append(new_contact)
        self.phone_no[phone] = new_contact
#linear seafrch
    def search_by_name(self, name: str):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return None
#hash map search
    def search_by_phone(self, phone: str):
        return self.phone_no.get(phone)

    