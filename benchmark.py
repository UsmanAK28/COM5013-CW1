import random
import string
import time

from contactslist import contactslist

random.seed(42)

def random_name() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=8))


def build_list(size: int) -> contactslist:
    contacts = contactslist()
    for i in range(size):
        contacts.add_contact(random_name(), str(i), "test@example.com", "Org")
    return contacts


if __name__ == "__main__":
    for size in [200, 2000, 10000]:
        contacts = build_list(size)

        start = time.perf_counter()
        contacts.insertion_sort_by_name()
        insertion_time = time.perf_counter() - start

        start = time.perf_counter()
        contacts.merge_sort_by_name()
        merge_time = time.perf_counter() - start

        print(f"{size:>6} contacts | insertion: {insertion_time:.4f}s | merge: {merge_time:.4f}s")

#binary search integration
        sorted_contacts = contacts.merge_sort_by_name()
        target = sorted_contacts[-1].name   

        start = time.perf_counter()
        for _ in range(100):
            contacts.search_by_name(target)
        linear_time = time.perf_counter() - start

        start = time.perf_counter()
        for _ in range(100):
            contacts.binary_search_by_name(sorted_contacts, target)
        binary_time = time.perf_counter() - start

        print(f"{size:>6} contacts | linear x100: {linear_time:.4f}s | binary x100: {binary_time:.4f}s")
