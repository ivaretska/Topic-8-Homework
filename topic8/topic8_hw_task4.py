def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Invalid input. Please check your data."
        except IndexError:
            return "Missing arguments. Please provide all required information."
        except Exception as e:
            return f"An unexpected error occurred: {e}"
    return inner

# Приклади функцій-обробників команд

@input_error
def add_contact(args, contacts):
    # Має отримати список [name, phone]
    name, phone = args
    contacts[name] = phone
    return f"Contact {name} added."

@input_error
def delete_contact(args, contacts):
    name = args[0]
    if name in contacts:
        del contacts[name]
        return f"Contact {name} deleted."
    else:
        raise KeyError

@input_error
def show_contact(args, contacts):
    name = args[0]
    if name in contacts:
        return f"{name}: {contacts[name]}"
    else:
        raise KeyError

@input_error
def list_contacts(args, contacts):
    if contacts:
        return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())
    else:
        return "No contacts found."
    
   
    # Приклад основного циклу роботи бота

contacts = {}

while True:
    user_input = input("Enter command: ")
    if user_input.lower() in ('exit', 'quit'):
        break
    parts = user_input.strip().split()
    command = parts[0].lower()
    args = parts[1:]

    if command == 'add':
        print(add_contact(args, contacts))
    elif command == 'delete':
        print(delete_contact(args, contacts))
    elif command == 'show':
        print(show_contact(args, contacts))
    elif command == 'list':
        print(list_contacts(args, contacts))
    else:
        print("Unknown command.")

