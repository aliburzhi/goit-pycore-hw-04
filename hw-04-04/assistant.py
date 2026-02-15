def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    try:
        name, phone = args
        if name in contacts:
            is_edit = input("Contact exists. Change? [y/n]: ").lower()
            while is_edit not in ['y', 'n']:
                is_edit = input("Wrong input. Try again [y/n]: ").lower()

            if is_edit == 'y':
                contacts[name] = phone
                return "Contact updated."
            else:
                return "Contact not changed."
        else:
            contacts[name] = phone
            return "Contact added."
    except ValueError:
        return "Error: invalid input. Use: add [name] [phone]"

def change_contact(args, contacts):
    try:
        name, phone = args
        if name in contacts:
            contacts[name] = phone
            return "Contact updated."
        else:
            is_add = input("Contact doesn't exist. Create new? [y/n]: ").lower()
            while is_add not in ['y', 'n']:
                is_add = input("Wrong input. Try again [y/n]: ").lower()

            if is_add == 'y':
                return add_contact(args, contacts)
            else:
                return "Contact was`t added."
    except ValueError:
        return "Error: invalid input. Use: change [name] [phone]"

def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return f"{name}: {contacts[name]}"
    else:
        return "Contact not found."

def show_all(contacts):
    if not contacts:
        return "No contacts saved."
    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

def main():
    print("Welcome to the assistant bot!")
    contacts = {}
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")
        elif command == 'add':
            print(add_contact(args, contacts))
        elif command == 'change':
            print(change_contact(args, contacts))
        elif command == 'phone':
            print(show_phone(args, contacts))
        elif command == 'all':
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
