import random
import string
import time

from contactslist import contactslist

book = contactslist()


def show_menu() -> None:
    print("\n [Contact Book] ")
    print("1. Add a contact")
    print("2. Search by name (linear search)")
    print("3. Search by name (binary search)")
    print("4. Search by phone (hash table)")
    print("5. List contacts sorted by name (merge sort)")
    print("6. Compare insertion sort vs merge sort")
    print("7. Load sample contacts")
    print("0. Exit")


def add_contact() -> None:
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    org = input("Organisation: ").strip()
    if name == "" or phone == "":
        print("Name and phone are required.")
        return
    book.add_contact(name, phone, email, org)
    print("Contact added.")


def show_result(contact) -> None:
    if contact is None:
        print("No contact found.")
    else:
        print(contact)


def search_name_linear() -> None:
    name = input("Name to search for: ").strip()
    show_result(book.search_by_name(name))


def search_name_binary() -> None:
    name = input("Name to search for: ").strip()
    sorted_contacts = book.merge_sort_by_name()   # binary search needs a sorted list
    show_result(book.binary_search_by_name(sorted_contacts, name))


def search_phone() -> None:
    phone = input("Phone to search for: ").strip()
    show_result(book.search_by_phone(phone))


def list_sorted() -> None:
    sorted_contacts = book.merge_sort_by_name()
    if not sorted_contacts:
        print("The contact book is empty.")
        return
    for contact in sorted_contacts[:10]:
        print(contact)
    if len(sorted_contacts) > 10:
        print(f"... and {len(sorted_contacts) - 10} more (showing the first 10)")


def compare_sorts() -> None:
    if not book.contacts:
        print("The contact book is empty.")
        return
    start = time.perf_counter()
    book.insertion_sort_by_name()
    insertion_time = time.perf_counter() - start

    start = time.perf_counter()
    book.merge_sort_by_name()
    merge_time = time.perf_counter() - start

    print(f"{len(book.contacts)} contacts")
    print(f"Insertion sort: {insertion_time:.4f}s")
    print(f"Merge sort:     {merge_time:.4f}s")


def load_sample() -> None:
    text = input("How many sample contacts? (e.g. 200 or 10000): ").strip()
    if not text.isdigit() or int(text) == 0:
        print("Please enter a whole number above 0.")
        return
    start_id = len(book.contacts)
    for i in range(int(text)):
        name = "".join(random.choices(string.ascii_lowercase, k=8))
        book.add_contact(name, str(start_id + i), "test@example.com", "Org")
    print(f"Added {text} sample contacts. Total: {len(book.contacts)}")


def main() -> None:
    actions = {
        "1": add_contact,
        "2": search_name_linear,
        "3": search_name_binary,
        "4": search_phone,
        "5": list_sorted,
        "6": compare_sorts,
        "7": load_sample,
    }
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid option, please try again.")
        else:
            action()


if __name__ == "__main__":
    main()