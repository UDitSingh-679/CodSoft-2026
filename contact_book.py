contacts = []

def display_menu():
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

def add_contact():
    print("\n-- Add New Contact --")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()
    
    # basic validation
    if name == "" or phone == "":
        print("Name and Phone Number are required!")
        return
        
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    print(f"Contact '{name}' added successfully.")

def view_contacts():
    print("\n-- Contact List --")
    if len(contacts) == 0:
        print("No contacts found.")
        return
        
    for i in range(len(contacts)):
        c = contacts[i]
        print(f"{i + 1}. {c['name']} - {c['phone']}")

def search_contact():
    print("\n-- Search Contact --")
    query = input("Enter name or phone number to search: ").strip().lower()
    
    found = False
    for c in contacts:
        if query in c['name'].lower() or query in c['phone']:
            print(f"\nName: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}")
            found = True
            
    if not found:
        print("No matching contacts found.")

def update_contact():
    print("\n-- Update Contact --")
    query = input("Enter the exact name of the contact to update: ").strip()
    
    for c in contacts:
        if c['name'].lower() == query.lower():
            print("Leave field empty to keep current value.")
            
            new_phone = input(f"Enter new phone (current: {c['phone']}): ").strip()
            new_email = input(f"Enter new email (current: {c['email']}): ").strip()
            new_address = input(f"Enter new address (current: {c['address']}): ").strip()
            
            # update only if they typed something
            if new_phone != "":
                c['phone'] = new_phone
            if new_email != "":
                c['email'] = new_email
            if new_address != "":
                c['address'] = new_address
                
            print("Contact updated successfully.")
            return
            
    print("Contact not found.")

def delete_contact():
    print("\n-- Delete Contact --")
    query = input("Enter the exact name of the contact to delete: ").strip()
    
    for i in range(len(contacts)):
        if contacts[i]['name'].lower() == query.lower():
            deleted_name = contacts[i]['name']
            del contacts[i]
            print(f"Contact '{deleted_name}' deleted successfully.")
            return
            
    print("Contact not found.")

def main():
    print("Welcome to the Contact Book!")
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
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
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
