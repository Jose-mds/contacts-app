
class Contact:
    """A single contact record."""

    def __init__(self, name, phone, email="", address=""):
        name = name.strip()
        phone = phone.strip()

        if not name:
            raise ValueError("Name cannot be empty.")

        if not phone or not all(c.isdigit() or c in "+- ()" for c in phone):
            raise ValueError("Phone must contain only digits, +, -, spaces or brackets.")

        self.name = name
        self.phone = phone
        self.email = email.strip()
        self.address = address.strip()

    def __repr__(self):
        return (f"Contact(name={self.name!r}, phone={self.phone!r}, "
                f"email={self.email!r}, address={self.address!r})")
