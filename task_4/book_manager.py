"""
Модуль для роботи з JSON файлами книг.
Забезпечує функціональність завантаження, фільтрації та додавання книг.
"""

import json
import os
import shutil
from datetime import datetime
from typing import List, Dict, Optional


class JSONBookManager:
    """Клас для управління даними книг у JSON форматі."""

    def __init__(self, json_file: str = "books.json"):
        """
        Ініціалізує менеджер JSON файлів.

        Args:
            json_file (str): Шлях до JSON файлу
        """
        self.json_file = json_file
        self.backup_dir = "data"

        # Створюємо папку для резервних копій
        os.makedirs(self.backup_dir, exist_ok=True)

        # Створюємо файл, якщо його не існує
        if not os.path.exists(json_file):
            self.create_initial_file()

    def create_initial_file(self):
        """Створює початковий JSON файл з прикладами книг."""
        initial_books = [
            {
                "назва": "Приклад книги",
                "автор": "Невідомий автор",
                "рік": 2024,
                "наявність": True
            }
        ]

        self.save_books(initial_books)
        print(f"Створено новий JSON файл: {self.json_file}")

    def backup_file(self):
        """Створює резервну копію поточного JSON файлу."""
        if os.path.exists(self.json_file):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"books_backup_{timestamp}.json"
            backup_path = os.path.join(self.backup_dir, backup_name)
            shutil.copy2(self.json_file, backup_path)
            print(f"Створено резервну копію: {backup_path}")
            return backup_path
        return None

    def load_books(self) -> List[Dict]:
        """
        Завантажує всі книги з JSON файлу.

        Returns:
            List[Dict]: Список словників з даними книг
        """
        try:
            with open(self.json_file, 'r', encoding='utf-8') as file:
                books = json.load(file)
                return books

        except FileNotFoundError:
            print(f"Файл {self.json_file} не знайдено!")
            return []
        except json.JSONDecodeError as e:
            print(f"Помилка парсингу JSON: {e}")
            return []
        except Exception as e:
            print(f"Помилка завантаження файлу: {e}")
            return []

    def save_books(self, books: List[Dict]):
        """
        Зберігає список книг у JSON файл.

        Args:
            books (List[Dict]): Список книг для збереження
        """
        try:
            with open(self.json_file, 'w', encoding='utf-8') as file:
                json.dump(books, file, ensure_ascii=False, indent=4)
            print(f"Дані успішно збережено у файл {self.json_file}")

        except Exception as e:
            print(f"Помилка збереження файлу: {e}")

    def get_available_books(self) -> List[Dict]:
        """
        Отримує список доступних книг (наявність: true).

        Returns:
            List[Dict]: Список доступних книг
        """
        books = self.load_books()
        available_books = [
            book for book in books if book.get("наявність", False)]
        return available_books

    def add_book(self, title: str, author: str, year: int, available: bool = True):
        """
        Додає нову книгу до JSON файлу.

        Args:
            title (str): Назва книги
            author (str): Автор книги
            year (int): Рік видання
            available (bool): Наявність книги
        """
        try:
            # Створюємо резервну копію перед змінами
            self.backup_file()

            # Завантажуємо поточні книги
            books = self.load_books()

            # Створюємо нову книгу
            new_book = {
                "назва": title,
                "автор": author,
                "рік": year,
                "наявність": available
            }

            # Додаємо до списку
            books.append(new_book)

            # Зберігаємо оновлений список
            self.save_books(books)

            status = "доступна" if available else "недоступна"
            print(
                f"Книгу '{title}' автора {author} ({year}) додано. Статус: {status}")

        except Exception as e:
            print(f"Помилка додавання книги: {e}")

    def search_books(self, query: str, field: str = "all") -> List[Dict]:
        """
        Пошук книг за критеріями.

        Args:
            query (str): Пошуковий запит
            field (str): Поле для пошуку ("назва", "автор", "рік", "all")

        Returns:
            List[Dict]: Знайдені книги
        """
        books = self.load_books()
        found_books = []

        query_lower = query.lower()

        for book in books:
            match = False

            if field == "all":
                # Пошук по всіх полях
                if (query_lower in book.get("назва", "").lower() or
                    query_lower in book.get("автор", "").lower() or
                        query in str(book.get("рік", ""))):
                    match = True
            elif field == "назва":
                if query_lower in book.get("назва", "").lower():
                    match = True
            elif field == "автор":
                if query_lower in book.get("автор", "").lower():
                    match = True
            elif field == "рік":
                if query in str(book.get("рік", "")):
                    match = True

            if match:
                found_books.append(book)

        return found_books

    def update_book_availability(self, title: str, available: bool) -> bool:
        """
        Оновлює статус наявності книги.

        Args:
            title (str): Назва книги
            available (bool): Новий статус наявності

        Returns:
            bool: True, якщо книгу знайдено та оновлено
        """
        try:
            # Створюємо резервну копію
            self.backup_file()

            books = self.load_books()

            for book in books:
                if book.get("назва", "").lower() == title.lower():
                    book["наявність"] = available
                    self.save_books(books)
                    status = "доступна" if available else "недоступна"
                    print(f"Статус книги '{title}' змінено на: {status}")
                    return True

            print(f"Книгу з назвою '{title}' не знайдено")
            return False

        except Exception as e:
            print(f"Помилка оновлення статусу: {e}")
            return False

    def get_statistics(self) -> Dict[str, int]:
        """
        Отримує статистику по книгах.

        Returns:
            Dict[str, int]: Словник зі статистикою
        """
        books = self.load_books()

        if not books:
            return {}

        available_count = len(
            [book for book in books if book.get("наявність", False)])
        unavailable_count = len(books) - available_count

        # Статистика по рокам
        years = [book.get("рік", 0) for book in books if book.get("рік")]
        oldest_year = min(years) if years else 0
        newest_year = max(years) if years else 0

        # Підрахунок унікальних авторів
        authors = set(book.get("автор", "")
                      for book in books if book.get("автор"))

        stats = {
            'загальна_кількість': len(books),
            'доступні': available_count,
            'недоступні': unavailable_count,
            'унікальні_автори': len(authors),
            'найстаріша_книга': oldest_year,
            'найновіша_книга': newest_year
        }

        return stats

    def display_books(self, books: List[Dict] = None, show_availability: bool = True):
        """
        Виводить дані книг у форматованому вигляді.

        Args:
            books (List[Dict], optional): Список книг для виводу
            show_availability (bool): Показувати статус наявності
        """
        if books is None:
            books = self.load_books()

        if not books:
            print("Немає даних для відображення")
            return

        print("\n" + "=" * 80)
        print(f"{'№':<3} {'Назва':<25} {'Автор':<20} {'Рік':<6} {'Статус':<12}")
        print("-" * 80)

        for i, book in enumerate(books, 1):
            title = book.get("назва", "Невідома")[:24]
            author = book.get("автор", "Невідомий")[:19]
            year = book.get("рік", "Н/В")

            if show_availability:
                status = "✅ Доступна" if book.get(
                    "наявність", False) else "❌ Недоступна"
            else:
                status = ""

            print(f"{i:<3} {title:<25} {author:<20} {year:<6} {status:<12}")

        print("=" * 80)
        print(f"Всього книг: {len(books)}")


def main():
    """Демонстрація роботи з JSON файлами."""
    print("СИСТЕМА УПРАВЛІННЯ БІБЛІОТЕКОЮ")
    print("=" * 50)

    # Створюємо менеджер
    manager = JSONBookManager()

    # Читаємо та відображаємо всі книги
    print("\n1. Усі книги в бібліотеці:")
    manager.display_books()

    # Показуємо тільки доступні книги
    print("\n2. Доступні книги:")
    available_books = manager.get_available_books()
    if available_books:
        manager.display_books(available_books)
    else:
        print("Немає доступних книг")

    # Додаємо нову книгу
    print("\n3. Додавання нової книги:")
    manager.add_book("Енеїда", "Іван Котляревський", 1798, True)

    # Показуємо оновлені дані
    print("\n4. Оновлені дані:")
    manager.display_books()

    # Пошук книг
    print("\n5. Пошук книг за автором 'Шевченко':")
    found_books = manager.search_books("Шевченко", "автор")
    manager.display_books(found_books)

    # Статистика
    print("\n6. Статистика бібліотеки:")
    stats = manager.get_statistics()
    if stats:
        for key, value in stats.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

    print("\n" + "=" * 50)
    print("Демонстрація завершена!")


if __name__ == "__main__":
    main()
