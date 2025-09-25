"""
Основний демонстраційний файл для роботи з JSON даними книг.
Показує інтерактивне меню для управління бібліотекою.
"""

from book_manager import JSONBookManager
import os


def clear_screen():
    """Очищає екран консолі."""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    """Відображає головне меню."""
    print("\n" + "=" * 60)
    print("           СИСТЕМА УПРАВЛІННЯ БІБЛІОТЕКОЮ")
    print("=" * 60)
    print("1. Показати всі книги")
    print("2. Показати доступні книги")
    print("3. Додати нову книгу")
    print("4. Знайти книгу")
    print("5. Змінити статус наявності")
    print("6. Показати статистику")
    print("7. Створити резервну копію")
    print("0. Вийти")
    print("=" * 60)


def add_book_interactive(manager):
    """Інтерактивне додавання книги."""
    print("\n=== ДОДАВАННЯ НОВОЇ КНИГИ ===")

    try:
        title = input("Введіть назву книги: ").strip()
        if not title:
            print("Назва не може бути порожньою!")
            return

        author = input("Введіть автора книги: ").strip()
        if not author:
            print("Автор не може бути порожнім!")
            return

        year = int(input("Введіть рік видання: "))
        if year < 1000 or year > 2030:
            print("Рік має бути між 1000 та 2030!")
            return

        available_input = input(
            "Книга доступна? (y/n, за замовчуванням y): ").strip().lower()
        available = available_input != 'n'

        manager.add_book(title, author, year, available)
        print("Книгу успішно додано!")

    except ValueError:
        print("Помилка: введіть коректний рік!")
    except Exception as e:
        print(f"Помилка: {e}")


def search_books_interactive(manager):
    """Інтерактивний пошук книг."""
    print("\n=== ПОШУК КНИГ ===")
    print("1. Пошук по назві")
    print("2. Пошук по автору")
    print("3. Пошук по року")
    print("4. Пошук по всіх полях")

    try:
        choice = input("Виберіть тип пошуку (1-4): ").strip()

        field_map = {
            "1": "назва",
            "2": "автор",
            "3": "рік",
            "4": "all"
        }

        if choice not in field_map:
            print("Невірний вибір!")
            return

        query = input("Введіть пошуковий запит: ").strip()
        if not query:
            print("Пошуковий запит не може бути порожнім!")
            return

        field = field_map[choice]
        found_books = manager.search_books(query, field)

        if found_books:
            print(f"\nЗнайдено {len(found_books)} книг:")
            manager.display_books(found_books)
        else:
            print("Книг за заданими критеріями не знайдено.")

    except Exception as e:
        print(f"Помилка: {e}")


def change_availability_interactive(manager):
    """Інтерактивна зміна статусу наявності."""
    print("\n=== ЗМІНА СТАТУСУ НАЯВНОСТІ ===")

    try:
        title = input("Введіть назву книги: ").strip()
        if not title:
            print("Назва не може бути порожньою!")
            return

        # Показуємо поточний статус
        books = manager.load_books()
        current_book = None
        for book in books:
            if book.get("назва", "").lower() == title.lower():
                current_book = book
                break

        if not current_book:
            print(f"Книгу '{title}' не знайдено!")
            return

        current_status = "доступна" if current_book.get(
            "наявність", False) else "недоступна"
        print(f"Поточний статус книги '{title}': {current_status}")

        new_status = input(
            "Новий статус (доступна/недоступна): ").strip().lower()

        if new_status in ['доступна', 'доступна', 'yes', 'y', 'так', 'т']:
            available = True
        elif new_status in ['недоступна', 'недоступна', 'no', 'n', 'ні', 'н']:
            available = False
        else:
            print("Невірний статус! Використовуйте 'доступна' або 'недоступна'")
            return

        manager.update_book_availability(title, available)

    except Exception as e:
        print(f"Помилка: {e}")


def show_detailed_statistics(manager):
    """Показує детальну статистику."""
    print("\n=== ДЕТАЛЬНА СТАТИСТИКА БІБЛІОТЕКИ ===")

    stats = manager.get_statistics()

    if not stats:
        print("Немає даних для статистики.")
        return

    print(f"📚 Загальна кількість книг: {stats['загальна_кількість']}")
    print(f"✅ Доступні книги: {stats['доступні']}")
    print(f"❌ Недоступні книги: {stats['недоступні']}")
    print(f"👥 Унікальні автори: {stats['унікальні_автори']}")
    print(f"📅 Найстаріша книга: {stats['найстаріша_книга']} рік")
    print(f"📅 Найновіша книга: {stats['найновіша_книга']} рік")

    # Додаткова аналітика
    books = manager.load_books()
    if books:
        # Топ авторів
        author_count = {}
        for book in books:
            author = book.get("автор", "Невідомий")
            author_count[author] = author_count.get(author, 0) + 1

        print(f"\n📖 Автори з найбільшою кількістю книг:")
        sorted_authors = sorted(author_count.items(),
                                key=lambda x: x[1], reverse=True)
        for author, count in sorted_authors[:5]:  # Топ 5
            print(f"   {author}: {count} книг(и)")

        # Розподіл по століттях
        century_count = {}
        for book in books:
            year = book.get("рік", 0)
            if year > 0:
                century = (year - 1) // 100 + 1
                century_count[century] = century_count.get(century, 0) + 1

        if century_count:
            print(f"\n📊 Розподіл по століттях:")
            for century in sorted(century_count.keys()):
                count = century_count[century]
                print(f"   {century} століття: {count} книг(и)")


def main():
    """Основна функція програми."""
    manager = JSONBookManager()

    # Привітання
    clear_screen()
    print("Ласкаво просимо до системи управління бібліотекою!")
    print("Тут ви можете керувати колекцією книг у JSON форматі.")
    input("Натисніть Enter для продовження...")

    while True:
        clear_screen()
        show_menu()

        try:
            choice = input("\nВиберіть опцію (0-7): ").strip()

            if choice == "0":
                print("\nДякуємо за використання бібліотечної системи! До побачення! 📚")
                break

            elif choice == "1":
                print("\n=== ВСІ КНИГИ В БІБЛІОТЕЦІ ===")
                manager.display_books()
                input("\nНатисніть Enter для продовження...")

            elif choice == "2":
                print("\n=== ДОСТУПНІ КНИГИ ===")
                available_books = manager.get_available_books()
                if available_books:
                    manager.display_books(available_books)
                else:
                    print("Немає доступних книг у бібліотеці.")
                input("\nНатисніть Enter для продовження...")

            elif choice == "3":
                add_book_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "4":
                search_books_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "5":
                change_availability_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "6":
                show_detailed_statistics(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "7":
                print("\n=== СТВОРЕННЯ РЕЗЕРВНОЇ КОПІЇ ===")
                backup_path = manager.backup_file()
                if backup_path:
                    print(f"Резервна копія створена: {backup_path}")
                else:
                    print("Не вдалося створити резервну копію.")
                input("\nНатисніть Enter для продовження...")

            else:
                print("❌ Невірний вибір! Спробуйте ще раз.")
                input("\nНатисніть Enter для продовження...")

        except KeyboardInterrupt:
            print("\n\nПрограма перервана користувачем. До побачення!")
            break
        except Exception as e:
            print(f"❌ Сталася помилка: {e}")
            input("\nНатисніть Enter для продовження...")


if __name__ == "__main__":
    main()
