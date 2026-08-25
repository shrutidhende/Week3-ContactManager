# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import csv
import os
import re

contacts = {} # Main dictionary - keys are names, values are nested dict

# Helper functions to validate
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_email(email):
    return "@" in email and "." in email

# Step 3: CRUD Functions
def add_contact():
    name = input("Enter Name: ").strip().title()
    if not name:
        print("Name cannot be empty!")
        return
    if name in contacts:
        print(f"{name} already exists!")
        return

    phone = input("Enter Phone (10 digit): ").strip()
    if not validate_phone(phone):
        print("Invalid phone number! Must be 10 digits.")
        return

    email = input("Enter Email: ").strip()
    if email and not validate_email(email):
        print("Invalid email!")
        return

    address = input("Enter Address: ").strip()
    group = input("Enter Group (Friends/Family/Work): ").strip().title() or "General"

    # Nested dictionary
    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }
    print(f"Contact {name} added successfully!")
    save_to_file()

def search_contact():
    search = input("Enter name to search: ").strip().lower()
    found = False
    for name, details in contacts.items():
        if search in name.lower() or search in details['phone']:
            print(f"\nName: {name}")
            print(f" Phone: {details['phone']}, Email: {details['email']}, Address: {details['address']}, Group: {details['group']}")
            found = True
    if not found:
        print("No contact found!")

def update_contact():
    name = input("Enter Name to update: ").strip().title()
    if name not in contacts:
        print("Contact not found!")
        return
    print(f"Current details: {contacts[name]}")
    phone = input("Enter new Phone (leave empty to keep same): ").strip()
    if phone:
        if validate_phone(phone):
            contacts[name]['phone'] = phone
        else:
            print("Invalid phone!")
            return

    email = input("Enter new Email (leave empty to keep same): ").strip()
    if email:
        contacts[name]['email'] = email

    address = input("Enter new Address: ").strip()
    if address:
        contacts[name]['address'] = address

    print("Contact updated!")
    save_to_file()

def delete_contact():
    name = input("Enter Name to delete: ").strip().title()
    if name not in contacts:
        print("Contact not found!")
        return
    confirm = input(f"Are you sure to delete {name}? (y/n): ").lower()
    if confirm == 'y':
        del contacts[name]
        print("Contact deleted!")
        save_to_file()

def display_all():
    if not contacts:
        print("No contacts to display!")
        return
    print("\n--- All Contacts ---")
    for name, details in contacts.items():
        print(f"Name: {name} | Phone: {details['phone']} | Email: {details['email']} | Group: {details['group']}")
    print(f"Total Contacts: {len(contacts)}")

# Step 4: File Operations
def save_to_file():
    with open("contacts.json", "w") as f:
        json.dump(contacts, f, indent=4)
    # Backup
    with open("contacts_backup.json", "w") as f:
        json.dump(contacts, f, indent=4)

def load_from_file():
    global contacts
    if os.path.exists("contacts.json"):
        try:
            with open("contacts.json", "r") as f:
                contacts = json.load(f)
            print("Contacts loaded from file.")
        except:
            contacts = {}

# Step 6: Advanced Features
def export_to_csv():
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Address", "Group"])
        for name, details in contacts.items():
            writer.writerow([name, details['phone'], details['email'], details['address'], details['group']])
    print("Exported to contacts.csv")

def statistics():
    print(f"\nTotal Contacts: {len(contacts)}")
    groups = {}
    for details in contacts.values():
        g = details.get('group', 'General')
        groups[g] = groups.get(g, 0) + 1
    print("Groups:", groups)

# Step 5: User Interface
def main_menu():
    load_from_file()
    while True:
        print("\n===== Contact Management System =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Export to CSV")
        print("7. Statistics")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            add_contact()
        elif choice == '2':
            search_contact()
        elif choice == '3':
            update_contact()
        elif choice == '4':
            delete_contact()
        elif choice == '5':
            display_all()
        elif choice == '6':
            export_to_csv()
        elif choice == '7':
            statistics()
        elif choice == '8':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-8")

if __name__ == "__main__":
    main_menu()