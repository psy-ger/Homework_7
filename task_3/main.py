"""
Основний демонстраційний файл для роботи з CSV даними студентів.
Показує інтерактивне меню для управління даними.
"""

from csv_manager import CSVStudentManager
import os


def clear_screen():
    """Очищає екран консолі."""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    """Відображає головне меню."""
    print("\n" + "=" * 60)
    print("           СИСТЕМА УПРАВЛІННЯ СТУДЕНТАМИ")
    print("=" * 60)
    print("1. Показати всіх студентів")
    print("2. Показати статистику")
    print("3. Додати нового студента")
    print("4. Фільтрувати студентів")
    print("5. Створити резервну копію")
    print("6. Обчислити середню оцінку")
    print("0. Вийти")
    print("=" * 60)


def add_student_interactive(manager):
    """Інтерактивне додавання студента."""
    print("\n=== ДОДАВАННЯ НОВОГО СТУДЕНТА ===")

    try:
        name = input("Введіть ім'я студента: ").strip()
        if not name:
            print("Ім'я не може бути порожнім!")
            return

        age = int(input("Введіть вік студента: "))
        if age < 16 or age > 100:
            print("Вік має бути між 16 та 100 років!")
            return

        grade = float(input("Введіть оцінку студента (0-100): "))
        if grade < 0 or grade > 100:
            print("Оцінка має бути між 0 та 100!")
            return

        manager.add_student(name, age, grade)
        print("Студента успішно додано!")

    except ValueError:
        print("Помилка: введіть коректні числові значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def filter_students_interactive(manager):
    """Інтерактивне фільтрування студентів."""
    print("\n=== ФІЛЬТРУВАННЯ СТУДЕНТІВ ===")
    print("Залиште поле порожнім, щоб пропустити фільтр")

    try:
        min_grade_str = input("Мінімальна оцінка: ").strip()
        min_grade = float(min_grade_str) if min_grade_str else None

        max_grade_str = input("Максимальна оцінка: ").strip()
        max_grade = float(max_grade_str) if max_grade_str else None

        min_age_str = input("Мінімальний вік: ").strip()
        min_age = int(min_age_str) if min_age_str else None

        max_age_str = input("Максимальний вік: ").strip()
        max_age = int(max_age_str) if max_age_str else None

        filtered_students = manager.filter_students(
            min_grade, max_grade, min_age, max_age)

        if filtered_students:
            print(f"\nЗнайдено {len(filtered_students)} студентів:")
            manager.display_students(filtered_students)
        else:
            print("Не знайдено студентів за заданими критеріями.")

    except ValueError:
        print("Помилка: введіть коректні числові значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def show_detailed_statistics(manager):
    """Показує детальну статистику."""
    print("\n=== ДЕТАЛЬНА СТАТИСТИКА ===")

    stats = manager.get_statistics()

    if not stats:
        print("Немає даних для статистики.")
        return

    print(f"📊 Загальна кількість студентів: {stats['кількість_студентів']}")
    print(f"📈 Середня оцінка: {stats['середня_оцінка']}")
    print(f"🔻 Мінімальна оцінка: {stats['мінімальна_оцінка']}")
    print(f"🔺 Максимальна оцінка: {stats['максимальна_оцінка']}")
    print(f"👥 Середній вік: {stats['середній_вік']} років")
    print(f"👶 Наймолодший: {stats['мінімальний_вік']} років")
    print(f"👴 Найстарший: {stats['максимальний_вік']} років")

    # Додаткова аналітика
    students = manager.read_students()
    if students:
        excellent = len([s for s in students if s['Оцінка'] >= 90])
        good = len([s for s in students if 80 <= s['Оцінка'] < 90])
        satisfactory = len([s for s in students if 60 <= s['Оцінка'] < 80])
        unsatisfactory = len([s for s in students if s['Оцінка'] < 60])

        print(f"\n📋 Розподіл за оцінками:")
        print(f"   Відмінно (90-100): {excellent} студентів")
        print(f"   Добре (80-89): {good} студентів")
        print(f"   Задовільно (60-79): {satisfactory} студентів")
        print(f"   Незадовільно (<60): {unsatisfactory} студентів")


def main():
    """Основна функція програми."""
    manager = CSVStudentManager()

    # Привітання
    clear_screen()
    print("Ласкаво просимо до системи управління студентами!")
    input("Натисніть Enter для продовження...")

    while True:
        clear_screen()
        show_menu()

        try:
            choice = input("\nВиберіть опцію (0-6): ").strip()

            if choice == "0":
                print("\nДякуємо за використання програми! До побачення! 👋")
                break

            elif choice == "1":
                print("\n=== ВСІ СТУДЕНТИ ===")
                manager.display_students()
                input("\nНатисніть Enter для продовження...")

            elif choice == "2":
                show_detailed_statistics(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "3":
                add_student_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "4":
                filter_students_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "5":
                print("\n=== СТВОРЕННЯ РЕЗЕРВНОЇ КОПІЇ ===")
                backup_path = manager.backup_file()
                if backup_path:
                    print(f"Резервна копія створена: {backup_path}")
                else:
                    print("Не вдалося створити резервну копію.")
                input("\nНатисніть Enter для продовження...")

            elif choice == "6":
                print("\n=== СЕРЕДНЯ ОЦІНКА ===")
                avg = manager.calculate_average_grade()
                if avg:
                    print(f"📊 Середня оцінка всіх студентів: {avg}")
                else:
                    print("Немає даних для обчислення середньої оцінки.")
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
