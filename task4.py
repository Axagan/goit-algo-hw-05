def input_error(func):
    
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."
    return inner


def parse_input(user_input):
    
    cmd, *args = user_input.split()
    return cmd.strip().lower(), args


@input_error
def add_contact(args, contacts):
    
    name, phone = args  # може викликати ValueError, якщо не 2 аргументи
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    raise KeyError  # викликаємо помилку, якщо контакту немає


@input_error
def show_phone(args, contacts):
    
    name = args[0]  # може викликати IndexError, якщо аргумент не передано
    return contacts[name]  # може викликати KeyError, якщо немає в словнику


@input_error
def show_all(contacts):
    
    if not contacts:
        return "No contacts yet."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        if not user_input.strip():
            continue

        command, args = parse_input(user_input)

        if command in ["exit", "close"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
