# Represents one contact and stores their personal contact details.
class Contact:
    """A single contact record."""

    def __init__(self, name, phone, email="", address=""):
        name = name.strip()
        phone = phone.strip()

# prevents the contact from being created without a name.
        if not name:
            raise ValueError("Name cannot be empty.")

# checks that the phone number only contains specific characters
# this prevents letters and other incorrect characters from being added
        if not phone or not all(c.isdigit() or c in "+- ()" for c in phone):
            raise ValueError("Phone must contain only digits, +, -, spaces or brackets.")

        self.name = name
        self.phone = phone
        self.email = email.strip()
        self.address = address.strip()

# controls how a contact is displayed when printed
    def __repr__(self):
        return (f"Contact(name={self.name!r}, phone={self.phone!r}, "
                f"email={self.email!r}, address={self.address!r})")
