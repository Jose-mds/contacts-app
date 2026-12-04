from contact import Contact
from hashmap import HashMap
from contact_book import ContactBook


# hashMap tests
# tests insertion, retrieval, updating, removal and resizing

def test_put_and_get():
    contacts = HashMap()
    contacts.put("John Smith", "07123456789")

    assert contacts.get("John Smith") == "07123456789"


def test_update_existing_contact():
    contacts = HashMap()
    contacts.put("John Smith", "07123456789")
    contacts.put("John Smith", "07987654321")

    assert contacts.get("John Smith") == "07987654321"
    assert len(contacts) == 1


def test_remove_contact():
    contacts = HashMap()
    contacts.put("John Smith", "07123456789")

    result = contacts.remove("John Smith")

    assert result is True
    assert contacts.get("John Smith") is None
    assert len(contacts) == 0


def test_remove_missing_contact():
    contacts = HashMap()

    result = contacts.remove("Unknown")

    assert result is False

# checks the hash map doubles its capacity when the load factor exceeds 0.75
def test_hashmap_resizes():
    contacts = HashMap()

    for i in range(7):
        contacts.put(f"Contact {i}", f"0712345678{i}")

    assert contacts.capacity == 16
    assert len(contacts) == 7


# contact tests
# tests contact creation and checks that invalid information is rejected

def test_create_contact():
    contact = Contact("John Smith", "07123456789", "john@email.com")

    assert contact.name == "John Smith"
    assert contact.phone == "07123456789"
    assert contact.email == "john@email.com"


def test_contact_rejects_empty_name():
    try:
        Contact("", "07123456789")
        assert False
    except ValueError:
        assert True


def test_contact_rejects_invalid_phone():
    try:
        Contact("John Smith", "phone123")
        assert False
    except ValueError:
        assert True


# contactBook tests
# tests the main contact management features including searching and sorting

def test_add_and_find_contact():
    book = ContactBook()
    contact = Contact("John Smith", "07123456789")

    book.add(contact)

    assert book.find("John Smith") == contact
    assert len(book.contacts) == 1


def test_contactbook_rejects_duplicate_name():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))

    try:
        book.add(Contact("John Smith", "07987654321"))
        assert False
    except ValueError:
        assert True


def test_contactbook_update():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))

    result = book.update("John Smith", phone="07987654321")

    assert result is True
    assert book.find("John Smith").phone == "07987654321"


def test_contactbook_remove():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))

    result = book.remove("John Smith")

    assert result is True
    assert book.find("John Smith") is None


def test_contacts_are_sorted():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))
    book.add(Contact("Alice Brown", "07234567890"))
    book.add(Contact("Joanna Lee", "07345678901"))

    names = [contact.name for contact in book.all_sorted()]

    assert names == ["Alice Brown", "Joanna Lee", "John Smith"]

# checks that searching for a name prefix returns the correct matching contact
def test_search_by_name_prefix():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))
    book.add(Contact("Joanna Lee", "07345678901"))
    book.add(Contact("Alice Brown", "07234567890"))

    results = book.search_prefix("Jo")

    assert [contact.name for contact in results] == [
        "Joanna Lee",
        "John Smith"
    ]

# checks that a partial phone number can find the correct contact
def test_search_by_phone():
    book = ContactBook()
    book.add(Contact("John Smith", "07123456789"))
    book.add(Contact("Alice Brown", "07234567890"))

    results = book.search_phone("07123")

    assert [contact.name for contact in results] == ["John Smith"]
