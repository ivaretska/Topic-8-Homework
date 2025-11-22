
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