contacts = []  
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print(f"\nContact '{name}' added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("\nNo contacts found! Your contact book is empty.")
    else:
        print("\n----- CONTACT LIST -----")
        for i in range(len(contacts)):
            print(f"{i+1}. Name: {contacts[i]['name']}  |  Phone: {contacts[i]['phone']}")
        print("-------------------------")

def search_contact():
    key = input("Enter name or phone number to search: ")
    found = False

    for c in contacts:
        if key.lower() == c["name"].lower() or key == c["phone"]:
            print("\n----- CONTACT FOUND -----")
            print(f"Name: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}")
            print("--------------------------")
            found = True

    if not found:
        print("\nNo contact found with this name/number.")
def update_contact():
    view_contacts()
    if len(contacts) == 0:
        return

    num = int(input("Enter contact number to update: "))
    if num >= 1 and num <= len(contacts):
        print("Leave blank if you don't want to change that field.")
        new_name = input(f"New name ({contacts[num-1]['name']}): ")
        new_phone = input(f"New phone ({contacts[num-1]['phone']}): ")
        new_email = input(f"New email ({contacts[num-1]['email']}): ")
        new_address = input(f"New address ({contacts[num-1]['address']}): ")
        if new_name != "":
            contacts[num-1]["name"] = new_name
        if new_phone != "":
            contacts[num-1]["phone"] = new_phone
        if new_email != "":
            contacts[num-1]["email"] = new_email
        if new_address != "":
            contacts[num-1]["address"] = new_address

        print("\nContact updated successfully!")
    else:
        print("Invalid contact number!")

def delete_contact():
    view_contacts()
    if len(contacts) == 0:
        return

    num = int(input("Enter contact number to delete: "))
    if num >= 1 and num <= len(contacts):
        removed = contacts.pop(num-1)
        print(f"\nContact '{removed['name']}' deleted successfully!")
    else:
        print("Invalid contact number!")

while True:
    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        print("Thank you for using Contact Book. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1-6.")