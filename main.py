def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        total = 0
        count = 0

        for line in lines:
            name, salary = line.strip().split(",")
            total += int(salary)
            count += 1

        average = total / count
        return total, average

    except (FileNotFoundError, OSError):
        print(f"Файл {path} відсутній або пошкоджений.")
        return (0, 0)
    

    

def get_cats_info(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        cats_info = []

        for line in lines:
            cat_id, name, age = line.strip().split(",")
            cat_dict = {"id": cat_id, "name": name, "age": age}
            cats_info.append(cat_dict)

        return cats_info

    except (FileNotFoundError, OSError):
        print(f"Файл {path} відсутній або пошкоджений.")
        return []
    


import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

INDENT = "  "  

def print_tree(path: Path, indent: str = "") -> None:
    for entry in sorted(path.iterdir(), key=lambda p: p.name.lower()):
        if entry.is_dir():
            print(f"{indent}{Fore.BLUE}{entry.name}/{Style.RESET_ALL}")
            print_tree(entry, indent + INDENT)
        else:
            print(f"{indent}{Fore.GREEN}{entry.name}{Style.RESET_ALL}")

def main():
    if len(sys.argv) != 2:
        print("Використання: python hw03.py /шлях/до/директорії")
        sys.exit(1)

    root = Path(sys.argv[1])

    if not root.exists():
        print(f"Помилка: шлях '{root}' не існує.")
        sys.exit(1)

    if not root.is_dir():
        print(f"Помилка: шлях '{root}' не є директорією.")
        sys.exit(1)

    print(f"{Fore.BLUE}{root.resolve().name}/{Style.RESET_ALL}")
    print_tree(root, INDENT)

if __name__ == "__main__":
    main()




def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."


def show_phone(args, contacts):
    name, = args
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."


def show_all(contacts):
    if not contacts:
        return ""
    lines = [f"{name} {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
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

