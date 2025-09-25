"""
Основний демонстраційний файл для роботи з XML даними продуктів.
Показує інтерактивне меню для управління складом магазину.
"""

from xml_manager import XMLProductManager
import os


def clear_screen():
    """Очищає екран консолі."""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    """Відображає головне меню."""
    print("\n" + "=" * 60)
    print("           СИСТЕМА УПРАВЛІННЯ СКЛАДОМ МАГАЗИНУ")
    print("=" * 60)
    print("1. Показати всі товари")
    print("2. Знайти товар")
    print("3. Додати новий товар")
    print("4. Змінити кількість товару")
    print("5. Змінити ціну товару")
    print("6. Товари з низьким запасом")
    print("7. Показати статистику")
    print("8. Створити резервну копію")
    print("0. Вийти")
    print("=" * 60)


def add_product_interactive(manager):
    """Інтерактивне додавання товару."""
    print("\n=== ДОДАВАННЯ НОВОГО ТОВАРУ ===")

    try:
        name = input("Введіть назву товару: ").strip()
        if not name:
            print("Назва не може бути порожньою!")
            return

        price = float(input("Введіть ціну товару (грн): "))
        if price < 0:
            print("Ціна не може бути від'ємною!")
            return

        quantity = int(input("Введіть кількість товару: "))
        if quantity < 0:
            print("Кількість не може бути від'ємною!")
            return

        success = manager.add_product(name, price, quantity)
        if success:
            print("Товар успішно додано!")

    except ValueError:
        print("Помилка: введіть коректні числові значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def search_products_interactive(manager):
    """Інтерактивний пошук товарів."""
    print("\n=== ПОШУК ТОВАРІВ ===")

    try:
        query = input("Введіть назву товару для пошуку: ").strip()
        if not query:
            print("Пошуковий запит не може бути порожнім!")
            return

        found_products = manager.search_products(query)

        if found_products:
            print(f"\nЗнайдено {len(found_products)} товар(ів):")
            manager.display_products(found_products)
        else:
            print(f"Товари з назвою '{query}' не знайдено.")

    except Exception as e:
        print(f"Помилка: {e}")


def update_quantity_interactive(manager):
    """Інтерактивна зміна кількості товару."""
    print("\n=== ЗМІНА КІЛЬКОСТІ ТОВАРУ ===")

    try:
        name = input("Введіть назву товару: ").strip()
        if not name:
            print("Назва не може бути порожньою!")
            return

        # Показуємо поточну кількість
        products = manager.load_products()
        current_product = None
        for product in products:
            if product['name'].lower() == name.lower():
                current_product = product
                break

        if not current_product:
            print(f"Товар '{name}' не знайдено!")
            return

        current_quantity = current_product['quantity']
        print(f"Поточна кількість товару '{name}': {current_quantity}")

        new_quantity = int(input("Введіть нову кількість: "))
        if new_quantity < 0:
            print("Кількість не може бути від'ємною!")
            return

        success = manager.update_quantity(name, new_quantity)
        if success:
            print("Кількість успішно оновлена!")

    except ValueError:
        print("Помилка: введіть коректне числове значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def update_price_interactive(manager):
    """Інтерактивна зміна ціни товару."""
    print("\n=== ЗМІНА ЦІНИ ТОВАРУ ===")

    try:
        name = input("Введіть назву товару: ").strip()
        if not name:
            print("Назва не може бути порожньою!")
            return

        # Показуємо поточну ціну
        products = manager.load_products()
        current_product = None
        for product in products:
            if product['name'].lower() == name.lower():
                current_product = product
                break

        if not current_product:
            print(f"Товар '{name}' не знайдено!")
            return

        current_price = current_product['price']
        print(f"Поточна ціна товару '{name}': {current_price} грн")

        new_price = float(input("Введіть нову ціну (грн): "))
        if new_price < 0:
            print("Ціна не може бути від'ємною!")
            return

        success = manager.update_price(name, new_price)
        if success:
            print("Ціна успішно оновлена!")

    except ValueError:
        print("Помилка: введіть коректне числове значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def show_low_stock_interactive(manager):
    """Показує товари з низьким запасом."""
    print("\n=== ТОВАРИ З НИЗЬКИМ ЗАПАСОМ ===")

    try:
        threshold_input = input(
            "Введіть мінімальну кількість (за замовчуванням 10): ").strip()
        threshold = int(threshold_input) if threshold_input else 10

        if threshold < 0:
            print("Порогове значення не може бути від'ємним!")
            return

        low_stock_products = manager.get_low_stock_products(threshold)

        if low_stock_products:
            print(f"\nТовари з кількістю {threshold} або менше:")
            manager.display_products(low_stock_products)

            # Рекомендації
            print(
                f"\n⚠️  Рекомендується поповнити запаси для {len(low_stock_products)} товар(ів)")
        else:
            print(
                f"✅ Всі товари мають достатню кількість (більше {threshold})")

    except ValueError:
        print("Помилка: введіть коректне числове значення!")
    except Exception as e:
        print(f"Помилка: {e}")


def show_detailed_statistics(manager):
    """Показує детальну статистику."""
    print("\n=== ДЕТАЛЬНА СТАТИСТИКА СКЛАДУ ===")

    stats = manager.get_statistics()

    if not stats:
        print("Немає даних для статистики.")
        return

    print(
        f"📦 Загальна кількість товарів: {stats['загальна_кількість_товарів']}")
    print(
        f"📊 Загальна кількість на складі: {stats['загальна_кількість_на_складі']}")
    print(
        f"💰 Загальна вартість товарів: {stats['загальна_вартість_товарів']:.2f} грн")
    print(f"📈 Середня ціна: {stats['середня_ціна']:.2f} грн")
    print(f"🔻 Мінімальна ціна: {stats['мінімальна_ціна']:.2f} грн")
    print(f"🔺 Максимальна ціна: {stats['максимальна_ціна']:.2f} грн")
    print(f"📋 Середня кількість на товар: {stats['середня_кількість']:.2f}")

    # Додаткова аналітика
    products = manager.load_products()
    if products:
        # Найдорожчий та найдешевший товари
        most_expensive = max(products, key=lambda x: x['price'])
        cheapest = min(products, key=lambda x: x['price'])

        print(
            f"\n💎 Найдорожчий товар: {most_expensive['name']} ({most_expensive['price']:.2f} грн)")
        print(
            f"💸 Найдешевший товар: {cheapest['name']} ({cheapest['price']:.2f} грн)")

        # Товар з найбільшою кількістю
        most_quantity = max(products, key=lambda x: x['quantity'])
        print(
            f"📈 Найбільший запас: {most_quantity['name']} ({most_quantity['quantity']} шт)")


def main():
    """Основна функція програми."""
    manager = XMLProductManager()

    # Привітання
    clear_screen()
    print("Ласкаво просимо до системи управління складом магазину!")
    print("Тут ви можете керувати товарами у XML форматі.")
    input("Натисніть Enter для продовження...")

    while True:
        clear_screen()
        show_menu()

        try:
            choice = input("\nВиберіть опцію (0-8): ").strip()

            if choice == "0":
                print(
                    "\nДякуємо за використання системи управління складом! До побачення! 🏪")
                break

            elif choice == "1":
                print("\n=== ВСІ ТОВАРИ НА СКЛАДІ ===")
                manager.display_products()
                input("\nНатисніть Enter для продовження...")

            elif choice == "2":
                search_products_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "3":
                add_product_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "4":
                update_quantity_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "5":
                update_price_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "6":
                show_low_stock_interactive(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "7":
                show_detailed_statistics(manager)
                input("\nНатисніть Enter для продовження...")

            elif choice == "8":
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
