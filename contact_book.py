
from contact import Contact
from hashmap import HashMap
from sorting import merge_sort, lower_bound


class ContactBook:
    """Manages contacts using a custom hash map."""

    def __init__(self):
        self.contacts = HashMap()
        self._sorted_cache = None

    def add(self, contact):
        if self.contacts.contains(contact.name):
            raise ValueError("A contact with this name already exists.")

        self.contacts.put(contact.name, contact)
        self._sorted_cache = None

    def find(self, name):
        return self.contacts.get(name)

    def update(self, name, phone=None, email=None, address=None):
        contact = self.find(name)

        if contact is None:
            return False

        updated_contact = Contact(
            name=contact.name,
            phone=phone if phone is not None else contact.phone,
            email=email if email is not None else contact.email,
            address=address if address is not None else contact.address
        )

        self.contacts.put(name, updated_contact)
        self._sorted_cache = None
        return True

    def remove(self, name):
        removed = self.contacts.remove(name)

        if removed:
            self._sorted_cache = None

        return removed

    def all_sorted(self):
        if self._sorted_cache is None:
            contacts = list(self.contacts.values())
            self._sorted_cache = merge_sort(
                contacts,
                key=lambda contact: contact.name.lower()
            )

        return self._sorted_cache

    def search_prefix(self, prefix):
        prefix = prefix.lower()
        contacts = self.all_sorted()

        start = lower_bound(
            contacts,
            prefix,
            key=lambda contact: contact.name.lower()
        )

        results = []

        for contact in contacts[start:]:
            if contact.name.lower().startswith(prefix):
                results.append(contact)
            else:
                break

        return results

    def search_phone(self, phone):
        phone = phone.strip()

        return [
            contact
            for contact in self.contacts.values()
            if phone in contact.phone
        ]
