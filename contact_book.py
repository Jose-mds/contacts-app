from contact import Contact
from hashmap import HashMap
from sorting import merge_sort, lower_bound

# manages the contacts and connects the hash map with the sorting and searching algorithms
class ContactBook:
    """Manages contacts using a custom hash map."""

    def __init__(self):
        self.contacts = HashMap()
 # stores a cached alphabetical list of contacts None means the list needs to be created or refreshed
        self._sorted_cache = None

# adds a contact to the Hash Map and prevents duplicate names
    def add(self, contact):
        if self.contacts.contains(contact.name):
            raise ValueError("A contact with this name already exists.")

        self.contacts.put(contact.name, contact)
        self._sorted_cache = None

    def find(self, name):
        return self.contacts.get(name)

# updates an existing contact while keeping any details that were not changed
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

# removes a contact and refreshes the sorted cache if removal is successful
    def remove(self, name):
        removed = self.contacts.remove(name)

        if removed:
            self._sorted_cache = None

        return removed

# returns contacts in alphabetical order and reuses the cached list when possible
    def all_sorted(self):
        if self._sorted_cache is None:
            contacts = list(self.contacts.values())
            self._sorted_cache = merge_sort(
                contacts,
                key=lambda contact: contact.name.lower()
            )

        return self._sorted_cache

# searches for contacts whose name begins with the supplied prefix using Binary Search to find the starting position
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

# searches through stored contacts for a full or partial phone number. This operation takes O(n) time
    def search_phone(self, phone):
        phone = phone.strip()

        return [
            contact
            for contact in self.contacts.values()
            if phone in contact.phone
        ]
