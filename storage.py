from models import Contact


class ContactStore:

    def __init__(self):
        self.contacts = []
        self.next_id = 1

    def add_contact(self, name, email):

        contact = Contact(
            self.next_id,
            name,
            email
        )

        self.contacts.append(contact)
        self.next_id += 1

    def get_contacts(self):
        return self.contacts

    def find_contact(self, name):

        result = []

        for contact in self.contacts:

            if name.lower() in contact.name.lower():
                result.append(contact)

        return result

    def delete_contact(self, contact_id):

        for contact in self.contacts:

            if contact.id == contact_id:

                self.contacts.remove(contact)
                return True

        return Falses