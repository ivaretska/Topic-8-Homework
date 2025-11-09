# Task 1

def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        if n in cache:
            return cache[n]
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci
fib = caching_fibonacci()
print(fib(23))


# Task 2


import re
from typing import Generator, Callable

def generator_numbers(text: str) -> Generator[float, None, None]:
 
    pattern = r'(?<=\s)[+-]?\d+(?:\.\d+)?(?=\s)'
    for match in re.finditer(pattern, text):
        yield float(match.group())

def sum_profit(text: str, func: Callable) -> float:
    
    total = 0.0
    for number in func(text):
        total += number
    return total

text = "Прибуток складає 155.45 та 677.89, а втрати — 36.5."
total_profit = sum_profit(text, generator_numbers)
print(total_profit)


# Task 3

import sys
import re

def parse_log_line(line: str) -> dict:
    
    pattern = r'^(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+(?P<level>INFO|ERROR|DEBUG|WARNING)\s+(?P<message>.+)$'
    match = re.match(pattern, line.strip())
    if match:
        return match.groupdict()
    else:
        # Якщо рядок не відповідає формату, повертаємо None
        return None

def load_logs(file_path: str) -> list:
    
    logs = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                parsed_line = parse_log_line(line)
                if parsed_line:
                    logs.append(parsed_line)
                else:
                    # Можна додати логіку обробки некоректних рядків
                    pass
    except FileNotFoundError:
        print(f"Файл {file_path} не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)
    return logs

def filter_logs_by_level(logs: list, level: str) -> list:
    
    level_upper = level.upper()
    return list(filter(lambda log: log['level'] == level_upper, logs))

def count_logs_by_level(logs: list) -> dict:
  
    counts = {}
    for log in logs:
        lvl = log['level']
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts

def display_log_counts(counts: dict):
   
    print(f"{'Рівень логування':<10} | {'Кількість':<10}")
    print("-" * 25)
    for level, count in counts.items():
        print(f"{level:<10} | {count:<10}")

def main():
    # Обробка аргументів командного рядка
    if len(sys.argv) < 2:
        print("Використання: python script.py <шлях_до_файлу_логу> [рівень_логування]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) >= 3 else None

    logs = load_logs(file_path)

    if level_filter:
        # Вивести всі записи рівня
        filtered_logs = filter_logs_by_level(logs, level_filter)
        print(f"Записи рівня {level_filter.upper()}:")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} {log['level']} {log['message']}")
    else:
        # Вивести статистику по всіх рівнях
        counts = count_logs_by_level(logs)
        display_log_counts(counts)

if __name__ == "__main__":
    main()

   
   
   
    #Task 4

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
   

