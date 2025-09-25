"""
Основний демонстраційний файл для функцій пакету my_package.
Цей файл імпортує та демонструє використання всіх функцій з math_utils та string_utils.
"""

from .math_utils import factorial, gcd
from .string_utils import to_uppercase, strip_spaces


def demonstrate_math_functions():
    """Демонстрація функцій математичних утиліт."""
    print("=== Демонстрація математичних утиліт ===")
    
    # Демонстрація функції факторіала
    print("\n1. Функція факторіала:")
    test_numbers = [0, 1, 5, 7, 10]
    for num in test_numbers:
        result = factorial(num)
        print(f"factorial({num}) = {result}")
    
    # Демонстрація функції НСД
    print("\n2. Функція найбільшого спільного дільника (НСД):")
    test_pairs = [(12, 8), (15, 25), (17, 13), (100, 25), (48, 18)]
    for a, b in test_pairs:
        result = gcd(a, b)
        print(f"gcd({a}, {b}) = {result}")


def demonstrate_string_functions():
    """Демонстрація функцій рядкових утиліт."""
    print("\n=== Демонстрація рядкових утиліт ===")
    
    # Демонстрація функції перетворення у верхній регістр
    print("\n1. Функція перетворення у верхній регістр:")
    test_strings = ["привіт світ", "Python Programming", "мікс English та українська", "123 ABC"]
    for text in test_strings:
        result = to_uppercase(text)
        print(f"to_uppercase('{text}') = '{result}'")
    
    # Демонстрація функції видалення пробілів
    print("\n2. Функція видалення пробілів:")
    test_strings_with_spaces = [
        "   привіт світ   ",
        "\t\tPython\t\t",
        "   змішані   пробіли   ",
        "\n  переноси рядків та пробіли  \n",
        "без пробілів"
    ]
    for text in test_strings_with_spaces:
        result = strip_spaces(text)
        print(f"strip_spaces('{repr(text)}') = '{result}'")


def main():
    """Основна функція для запуску всіх демонстрацій."""
    print("Ласкаво просимо до демонстрації пакету My Package!")
    print("=" * 50)
    
    try:
        demonstrate_math_functions()
        demonstrate_string_functions()
        
        print("\n" + "=" * 50)
        print("Всі демонстрації успішно завершено!")
        
    except Exception as e:
        print(f"Під час демонстрації сталася помилка: {e}")


if __name__ == "__main__":
    main()