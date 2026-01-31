import json

def show_menu():
    print("\n--- PASSWORD MANAGER ---")
    print("1. Add Password")
    print("2. View All Passwords")
    print("3. Search by Website")
    print("4. Delete Password")
    print("5. Exit")

def load_passwords():
    try:
        with open("passwords.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_passwords(passwords):
    with open("passwords.json", "w") as f:
        json.dump(passwords, f, indent=4)

def add_password(passwords):
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    passwords.append({
        "website": website,
        "username": username,
        "password": password
    })

    print("✅ Password saved!")

def view_passwords(passwords):
    if not passwords:
        print("No passwords stored.")
        return

    for i, item in enumerate(passwords):
        print(f"""
{i + 1}.
Website : {item['website']}
Username: {item['username']}
Password: {item['password']}
""")

def search_password(passwords):
    search = input("Enter website name: ").lower()
    found = False

    for item in passwords:
        if search in item["website"].lower():
            print(f"""
Website : {item['website']}
Username: {item['username']}
Password: {item['password']}
""")
            found = True

    if not found:
        print("❌ No matching website found.")

def delete_password(passwords):
    view_passwords(passwords)
    index = int(input("Enter number to delete: ")) - 1

    removed = passwords.pop(index)
    print(f"🗑️ Deleted password for {removed['website']}")


def main():
    passwords = load_passwords()

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == "1":
            add_password(passwords)
        elif choice == "2":
            view_passwords(passwords)
        elif choice == "3":
            search_password(passwords)
        elif choice == "4":
            delete_password(passwords)
        elif choice == "5":
            save_passwords(passwords)
            print("👋 Exiting Password Manager")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()

