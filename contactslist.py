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
#will return a new list sorted by name (insertion ssort)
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
#also returns list sorted by name (merge sort)
    def merge_sort_by_name(self) -> list:
        return self._merge_sort(self.contacts)

    def _merge_sort(self, items: list) -> list: 
#in the case of 0 or 1 items already being sorted
        if len(items) <= 1:
            return items
#split list in half and sort each half
        middle = len(items) // 2
        left = self._merge_sort(items[:middle])
        right = self._merge_sort(items[middle:])
#merge sorted halves
        return self._merge(left, right)
    def _merge(self, left: list, right: list) -> list:
        merged = []
        i = 0
        j = 0
#take smaller front item from whichever list contains it
        while i < len(left) and j < len(right):
            if left[i].name.lower() <= right[j].name.lower():
                merged.append(left[i])
                i += 1 
            else: 
                merged.append(right[j])
                j += 1
#when one list runs out, add the leftovers from the otehr
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged 
#binary search (using list that is already sorted by name)    
    def binary_search_by_name(self, sorted_list: list, name: str):
        low = 0 
        high = len(sorted_list) - 1
        target = name.lower()

        while low <= high:
            middle = (low + high) // 2
            middle_name = sorted_list[middle].name.lower()

            if middle_name == target:
                return sorted_list[middle]
            elif middle_name < target:
                low = middle + 1 
            else:
                high = middle - 1
        return None

book = contactslist()
book.add_contact("Usman", "07111", "test@example.com", "Org")
book.add_contact("Alex", "07222", "test@example.com", "Org")
book.add_contact("Toby", "07333", "test@example.com", "Org")

sorted_contacts = book.merge_sort_by_name()
print(book.binary_search_by_name(sorted_contacts, "Toby"))   # finds toby
print(book.binary_search_by_name(sorted_contacts, "Usman"))   