from hashmap import HashMap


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


def test_hashmap_resizes():
    contacts = HashMap()

    for i in range(7):
        contacts.put(f"Contact {i}", f"0712345678{i}")

    assert contacts.capacity == 16
    assert len(contacts) == 7