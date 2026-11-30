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
#will return a new list sorted by name
    def insertion_sort_by_name(self) -> list: 
        sorted_list = self.contacts.copy()
        for i in range(1, len(sorted_list)):
            current = sorted_list[i]
            j = i - 1
            while j >= 0 and sorted_list[j].name.lower() > current.name.lower():
                sorted_list[j + 1] = sorted_list[j]
                j -= 1
            sorted_list[j + 1] = current
        return sorted_list