from contactslist import contactslist
from hashtable import HashTable


# HashTable

def test_hash_table_empty_get_returns_none():
    table = HashTable()
    assert table.get("anything") is None
    assert len(table) == 0


def test_hash_table_put_and_get():
    table = HashTable()
    table.put("07111", "Usman")
    assert table.get("07111") == "Usman"
    assert len(table) == 1


def test_hash_table_put_existing_key_updates_not_adds():
    table = HashTable()
    table.put("07111", "Usman")
    table.put("07111", "Usman Ali")
    assert table.get("07111") == "Usman Ali"
    assert len(table) == 1


def test_hash_table_remove():
    table = HashTable()
    table.put("07111", "Usman")
    assert table.remove("07111") is True
    assert table.get("07111") is None
    assert len(table) == 0


def test_hash_table_remove_missing_key_returns_false():
    table = HashTable()
    assert table.remove("nope") is False


def test_hash_table_collisions_are_chained():
    # tiny capacity and high load factor forces collisions without resizing
    table = HashTable(capacity=2, max_load_factor=100)
    for i in range(10):
        table.put(str(i), f"value {i}")
    assert len(table) == 10
    for i in range(10):
        assert table.get(str(i)) == f"value {i}"


def test_hash_table_resizes_and_keeps_all_entries():
    table = HashTable()
    start_capacity = table.capacity
    for i in range(1000):
        table.put(str(i), i)
    assert table.capacity > start_capacity
    assert len(table) == 1000
    for i in range(1000):
        assert table.get(str(i)) == i


# contactslist: search

def test_empty_list_searches_return_none():
    book = contactslist()
    assert book.search_by_name("Sam") is None
    assert book.search_by_phone("07111") is None


def test_add_and_search_by_name_and_phone():
    book = contactslist()
    book.add_contact("Usman", "07111", "u@example.com", "Org")
    assert book.search_by_name("Usman").phone == "07111"
    assert book.search_by_phone("07111").name == "Usman"


def test_search_missing_returns_none():
    book = contactslist()
    book.add_contact("Usman", "07111", "u@example.com", "Org")
    assert book.search_by_name("Donald") is None
    assert book.search_by_phone("00000") is None


def test_duplicate_phone_returns_latest_contact():
    book = contactslist()
    book.add_contact("Usman", "07111", "u@example.com", "Org")
    book.add_contact("Donald", "07111", "d@example.com", "Org")
    assert len(book.contacts) == 2
    assert book.search_by_phone("07111").name == "Donald"


# contactslist: sorting

def make_book(names):
    book = contactslist()
    for i, name in enumerate(names):
        book.add_contact(name, str(i), "test@example.com", "Org")
    return book


def names_of(contacts):
    return [c.name for c in contacts]


def test_sorts_handle_empty_list():
    book = contactslist()
    assert book.insertion_sort_by_name() == []
    assert book.merge_sort_by_name() == []


def test_sorts_handle_single_contact():
    book = make_book(["Usman"])
    assert names_of(book.insertion_sort_by_name()) == ["Usman"]
    assert names_of(book.merge_sort_by_name()) == ["Usman"]


def test_sorts_order_names_alphabetically_ignoring_case():
    book = make_book(["donald", "Usman", "alex", "Priya"])
    expected = ["alex", "donald", "Priya", "Usman"]
    assert names_of(book.insertion_sort_by_name()) == expected
    assert names_of(book.merge_sort_by_name()) == expected


def test_sorts_handle_duplicate_names():
    book = make_book(["Sam", "Alex", "Sam", "Alex"])
    expected = ["Alex", "Alex", "Sam", "Sam"]
    assert names_of(book.insertion_sort_by_name()) == expected
    assert names_of(book.merge_sort_by_name()) == expected


def test_sorting_does_not_change_original_order():
    book = make_book(["Usman", "Alex"])
    book.merge_sort_by_name()
    assert names_of(book.contacts) == ["Usman", "Alex"]


# contactslist: binary search

def test_binary_search_finds_every_contact():
    book = make_book(["donald", "Usman", "alex", "Priya", "Sam"])
    sorted_contacts = book.merge_sort_by_name()
    for name in ["donald", "Usman", "alex", "Priya", "Sam"]:
        assert book.binary_search_by_name(sorted_contacts, name).name == name


def test_binary_search_missing_and_empty():
    book = make_book(["alex", "Sam"])
    sorted_contacts = book.merge_sort_by_name()
    assert book.binary_search_by_name(sorted_contacts, "Zed") is None
    assert book.binary_search_by_name([], "Sam") is None


# empty values and values over 64 bits

def test_empty_string_fields_are_handled():
    book = contactslist()
    book.add_contact("", "", "", "")
    assert book.search_by_name("").phone == ""
    assert book.search_by_phone("").name == ""


def test_zero_value_phone_number():
    book = contactslist()
    book.add_contact("Zero", "0", "z@example.com", "Org")
    assert book.search_by_phone("0").name == "Zero"


def test_phone_number_larger_than_64_bits():
    huge = "9" * 40   # way further than a 64-bit integer
    book = contactslist()
    book.add_contact("Huge", huge, "h@example.com", "Org")
    assert book.search_by_phone(huge).name == "Huge"


# 1,000,000 contacts

def test_one_million_contacts():
    book = contactslist()
    for i in range(1_000_000):
        book.add_contact(f"name{i}", str(i), "test@example.com", "Org")

    assert len(book.contacts) == 1_000_000

    # hash table lookup still works at this size
    assert book.search_by_phone("999999").name == "name999999"
    assert book.search_by_phone("1000000") is None

    # merge sort handles it and the result is in order
    sorted_contacts = book.merge_sort_by_name()
    assert len(sorted_contacts) == 1_000_000
    for i in range(len(sorted_contacts) - 1):
        assert sorted_contacts[i].name.lower() <= sorted_contacts[i + 1].name.lower()

    # binary search finds a contact in the sorted list
    assert book.binary_search_by_name(sorted_contacts, "name500000").phone == "500000"