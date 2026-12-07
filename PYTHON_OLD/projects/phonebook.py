# Step 1 & 2 done
phonebook = {}

# Step 3: Menu-based user interface
while True:
    print("\n===== PHONEBOOK MENU =====")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        # Add new contact
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        phonebook[name] = phone
        print(f"✅ {name} added successfully!")

    elif choice == "2":
        # View all contacts
        if phonebook:
            print("\n📞 All Contacts:")
            for name, number in phonebook.items():
                print(f"{name} → {number}")
        else:
            print("No contacts found.")

    elif choice == "3":
        # Search contact
        name = input("Enter name to search: ")
        if name in phonebook:
            print(f"{name}'s number: {phonebook[name]}")
        else:
            print("❌ Contact not found.")

    elif choice == "4":
        # Delete contact
        name = input("Enter name to delete: ")
        if name in phonebook:
            del phonebook[name]
            print(f"🗑️ {name} deleted successfully!")
        else:
            print("❌ Contact not found.")

    elif choice == "5":
        # Exit program
        print("Exiting Phonebook. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number from 1–5.")
