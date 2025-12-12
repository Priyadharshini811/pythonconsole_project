contact = {}

def display_contact():
    print("\nName\t\tContact Number")
    print("-" * 30)
    for name, phone in contact.items():
        print(f"{name}\t\t{phone}")
    print()


while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add new contact")
    print("2. Search contact")
    print("3. Display contacts")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        continue

    if choice == 1:
        name = input("Enter the contact name: ")
        phone = input("Enter the mobile number: ")
        contact[name] = phone
        print("✔ Contact added successfully!")

    elif choice == 2:
        search_name = input("Enter the contact name to search: ")
        if search_name in contact:
            print(f"✔ {search_name}'s contact number is {contact[search_name]}")
        else:
            print("❌ Name not found in contact book.")

    elif choice == 3:
        if not contact:
            print("📭 Empty contact book.")
        else:
            display_contact()

    elif choice == 4:
        edit_contact = input("Enter the contact name to edit: ")
        if edit_contact in contact:
            phone = input("Enter the new mobile number: ")
            contact[edit_contact] = phone
            print("✔ Contact updated successfully!")
        else:
            print("❌ Name not found in contact book.")

    elif choice == 5:
        del_contact = input("Enter the contact name to delete: ")
        if del_contact in contact:
            confirm = input("Do you want to delete this contact (y/n)? ")
            if confirm.lower() == 'y':
                contact.pop(del_contact)
                print("✔ Contact deleted successfully!")
            else:
                print("❕ Delete cancelled.")
        else:
            print("❌ Name not found in contact book.")

    elif choice == 6:
        print("👋 Exiting Contact Book... Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please try again.")
