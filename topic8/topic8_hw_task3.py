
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
