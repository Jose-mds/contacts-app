from contact import Contact
from contact_book import ContactBook

# displays the available actions that the user can choose from
def display_menu():
    print("\n===== CONTACTS APP =====")
    print("1. Add contact")
    print("2. Find contact")
    print("3. Update contact")
    print("4. Remove contact")
    print("5. Display all contacts")
    print("6. Search by name prefix")
    print("7. Search by phone number")
    print("8. Exit")

# runs the Contacts App and handles the user's menu selections
def main():
# creates the contact book that stores contacts while the application is running
    book = ContactBook()

# repeats the menu until the user chooses to exit
    while True:
        display_menu()
# gets the users menu selection and removes any surrounding spaces
        choice = input("Choose an option (1-8): ").strip()

        try:
# checks the selected menu option and performs the corresponding action
            if choice == "1":
                name = input("Name: ")
                phone = input("Phone: ")
                email = input("Email: ")
                address = input("Address: ")

                contact = Contact(name, phone, email, address)
                book.add(contact)
                print("Contact added successfully.")

            elif choice == "2":
                name = input("Enter the name to find: ")
                contact = book.find(name)

                if contact:
                    print(contact)
                else:
                    print("Contact not found.")

            elif choice == "3":
                name = input("Enter the name to update: ")

                if book.find(name) is None:
                    print("Contact not found.")
                    continue

                phone = input("New phone (leave blank to keep current): ")
                email = input("New email (leave blank to keep current): ")
                address = input("New address (leave blank to keep current): ")

                book.update(
                    name,
                    phone=phone if phone else None,
                    email=email if email else None,
                    address=address if address else None
                )
                print("Contact updated successfully.")

            elif choice == "4":
                name = input("Enter the name to remove: ")

                if book.remove(name):
                    print("Contact removed successfully.")
                else:
                    print("Contact not found.")

            elif choice == "5":
                contacts = book.all_sorted()

                if contacts:
                    for contact in contacts:
                        print(contact)
                else:
                    print("Your contact book is empty.")

            elif choice == "6":
                prefix = input("Enter the beginning of the name: ")
                results = book.search_prefix(prefix)

                if results:
                    for contact in results:
                        print(contact)
                else:
                    print("No matching contacts found.")

            elif choice == "7":
                phone = input("Enter a phone number or part of one: ")
                results = book.search_phone(phone)

                if results:
                    for contact in results:
                        print(contact)
                else:
                    print("No matching contacts found.")

            elif choice == "8":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Please choose between 1 and 8.")

# handles invalid contact information without crashing the application
        except ValueError as error:
            print("Error:", error)

# runs the application only when this file is started directly
if __name__ == "__main__":
    main()
