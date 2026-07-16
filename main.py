from storage import ContactStore
from validation import validate_name, validate_email

store = ContactStore()

while True:

    print("\n====== CONTACT MANAGER ======")
    print("1. Add Contact")
    print("2. Show Contacts")
    print("3. Find Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        email = input("Enter Email: ")

        try:
            name = validate_name(name)
            email = validate_email(email)

            store.add_contact(name, email)

            print("\nContact Added Successfully!")

        except Exception as e:
            print(e)

    elif choice == "2":

        contacts = store.get_contacts()

        if len(contacts) == 0:
            print("No Contacts Found")

        else:
            for contact in contacts:
                print(contact.id, contact.name, contact.email)

    elif choice == "3":

        search = input("Enter Name to Search: ")

        result = store.find_contact(search)

        if len(result) == 0:
            print("No Contact Found")

        else:
            for contact in result:
                print(contact.id, contact.name, contact.email)

    elif choice == "4":

        contact_id = int(input("Enter Contact ID: "))

        deleted = store.delete_contact(contact_id)

        if deleted:
            print("Contact Deleted Successfully")
        else:
            print("Contact Not Found")

    elif choice == "5":

        print("Good Bye")
        break

    else:
        print("Invalid Choice")