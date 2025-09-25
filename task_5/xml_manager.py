"""
Модуль для роботи з XML файлами продуктів.
Забезпечує функціональність читання, зміни та збереження даних про товари магазину.
"""

import xml.etree.ElementTree as ET
import os
import shutil
from datetime import datetime
from typing import List, Dict, Optional


class XMLProductManager:
    """Клас для управління даними продуктів у XML форматі."""

    def __init__(self, xml_file: str = "products.xml"):
        """
        Ініціалізує менеджер XML файлів.

        Args:
            xml_file (str): Шлях до XML файлу
        """
        self.xml_file = xml_file
        self.backup_dir = "data"

        # Створюємо папку для резервних копій
        os.makedirs(self.backup_dir, exist_ok=True)

        # Створюємо файл, якщо його не існує
        if not os.path.exists(xml_file):
            self.create_initial_file()

    def create_initial_file(self):
        """Створює початковий XML файл з прикладами продуктів."""
        root = ET.Element("products")

        # Додаємо приклад продукту
        product = ET.SubElement(root, "product")
        ET.SubElement(product, "name").text = "Приклад товару"
        ET.SubElement(product, "price").text = "100"
        ET.SubElement(product, "quantity").text = "10"

        # Створюємо дерево та зберігаємо
        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")  # Форматування
        tree.write(self.xml_file, encoding="UTF-8", xml_declaration=True)

        print(f"Створено новий XML файл: {self.xml_file}")

    def backup_file(self):
        """Створює резервну копію поточного XML файлу."""
        if os.path.exists(self.xml_file):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"products_backup_{timestamp}.xml"
            backup_path = os.path.join(self.backup_dir, backup_name)
            shutil.copy2(self.xml_file, backup_path)
            print(f"Створено резервну копію: {backup_path}")
            return backup_path
        return None

    def load_products(self) -> List[Dict[str, str]]:
        """
        Завантажує всі продукти з XML файлу.

        Returns:
            List[Dict[str, str]]: Список словників з даними продуктів
        """
        products = []

        try:
            tree = ET.parse(self.xml_file)
            root = tree.getroot()

            for product in root.findall('product'):
                name = product.find('name')
                price = product.find('price')
                quantity = product.find('quantity')

                product_data = {
                    'name': name.text if name is not None else "Невідомо",
                    'price': float(price.text) if price is not None and price.text else 0.0,
                    'quantity': int(quantity.text) if quantity is not None and quantity.text else 0
                }

                products.append(product_data)

        except ET.ParseError as e:
            print(f"Помилка парсингу XML: {e}")
        except FileNotFoundError:
            print(f"Файл {self.xml_file} не знайдено!")
        except Exception as e:
            print(f"Помилка завантаження файлу: {e}")

        return products

    def save_products(self, products: List[Dict[str, str]]):
        """
        Зберігає список продуктів у XML файл.

        Args:
            products (List[Dict[str, str]]): Список продуктів для збереження
        """
        try:
            root = ET.Element("products")

            for product_data in products:
                product = ET.SubElement(root, "product")

                name_elem = ET.SubElement(product, "name")
                name_elem.text = str(product_data.get('name', ''))

                price_elem = ET.SubElement(product, "price")
                price_elem.text = str(product_data.get('price', 0))

                quantity_elem = ET.SubElement(product, "quantity")
                quantity_elem.text = str(product_data.get('quantity', 0))

            # Створюємо дерево та зберігаємо з форматуванням
            tree = ET.ElementTree(root)
            ET.indent(tree, space="    ")
            tree.write(self.xml_file, encoding="UTF-8", xml_declaration=True)

            print(f"Дані успішно збережено у файл {self.xml_file}")

        except Exception as e:
            print(f"Помилка збереження файлу: {e}")

    def add_product(self, name: str, price: float, quantity: int):
        """
        Додає новий продукт до XML файлу.

        Args:
            name (str): Назва продукту
            price (float): Ціна продукту
            quantity (int): Кількість на складі
        """
        try:
            # Створюємо резервну копію перед змінами
            self.backup_file()

            # Завантажуємо поточні продукти
            products = self.load_products()

            # Перевіряємо, чи не існує вже такий продукт
            for product in products:
                if product['name'].lower() == name.lower():
                    print(
                        f"Продукт '{name}' вже існує! Використовуйте функцію оновлення.")
                    return False

            # Створюємо новий продукт
            new_product = {
                'name': name,
                'price': price,
                'quantity': quantity
            }

            # Додаємо до списку
            products.append(new_product)

            # Зберігаємо оновлений список
            self.save_products(products)

            print(
                f"Продукт '{name}' (ціна: {price} грн, кількість: {quantity}) додано")
            return True

        except Exception as e:
            print(f"Помилка додавання продукту: {e}")
            return False

    def update_quantity(self, name: str, new_quantity: int) -> bool:
        """
        Оновлює кількість товару на складі.

        Args:
            name (str): Назва продукту
            new_quantity (int): Нова кількість

        Returns:
            bool: True, якщо продукт знайдено та оновлено
        """
        try:
            # Створюємо резервну копію
            self.backup_file()

            products = self.load_products()

            for product in products:
                if product['name'].lower() == name.lower():
                    old_quantity = product['quantity']
                    product['quantity'] = new_quantity

                    self.save_products(products)

                    print(
                        f"Кількість '{name}' змінено з {old_quantity} на {new_quantity}")
                    return True

            print(f"Продукт з назвою '{name}' не знайдено")
            return False

        except Exception as e:
            print(f"Помилка оновлення кількості: {e}")
            return False

    def update_price(self, name: str, new_price: float) -> bool:
        """
        Оновлює ціну продукту.

        Args:
            name (str): Назва продукту
            new_price (float): Нова ціна

        Returns:
            bool: True, якщо продукт знайдено та оновлено
        """
        try:
            self.backup_file()

            products = self.load_products()

            for product in products:
                if product['name'].lower() == name.lower():
                    old_price = product['price']
                    product['price'] = new_price

                    self.save_products(products)

                    print(
                        f"Ціна '{name}' змінена з {old_price} на {new_price} грн")
                    return True

            print(f"Продукт з назвою '{name}' не знайдено")
            return False

        except Exception as e:
            print(f"Помилка оновлення ціни: {e}")
            return False

    def search_products(self, query: str) -> List[Dict[str, str]]:
        """
        Пошук продуктів за назвою.

        Args:
            query (str): Пошуковий запит

        Returns:
            List[Dict[str, str]]: Знайдені продукти
        """
        products = self.load_products()
        found_products = []

        query_lower = query.lower()

        for product in products:
            if query_lower in product['name'].lower():
                found_products.append(product)

        return found_products

    def get_low_stock_products(self, threshold: int = 10) -> List[Dict[str, str]]:
        """
        Отримує продукти з низьким запасом.

        Args:
            threshold (int): Мінімальна кількість для визначення низького запасу

        Returns:
            List[Dict[str, str]]: Продукти з низьким запасом
        """
        products = self.load_products()
        low_stock = [
            product for product in products if product['quantity'] <= threshold]
        return low_stock

    def get_statistics(self) -> Dict[str, float]:
        """
        Отримує статистику по продуктах.

        Returns:
            Dict[str, float]: Словник зі статистикою
        """
        products = self.load_products()

        if not products:
            return {}

        total_products = len(products)
        total_quantity = sum(product['quantity'] for product in products)
        total_value = sum(product['price'] * product['quantity']
                          for product in products)

        prices = [product['price'] for product in products]
        quantities = [product['quantity'] for product in products]

        stats = {
            'загальна_кількість_товарів': total_products,
            'загальна_кількість_на_складі': total_quantity,
            'загальна_вартість_товарів': round(total_value, 2),
            'середня_ціна': round(sum(prices) / len(prices), 2) if prices else 0,
            'мінімальна_ціна': min(prices) if prices else 0,
            'максимальна_ціна': max(prices) if prices else 0,
            'середня_кількість': round(sum(quantities) / len(quantities), 2) if quantities else 0
        }

        return stats

    def display_products(self, products: List[Dict[str, str]] = None):
        """
        Виводить дані продуктів у форматованому вигляді.

        Args:
            products (List[Dict[str, str]], optional): Список продуктів для виводу
        """
        if products is None:
            products = self.load_products()

        if not products:
            print("Немає даних для відображення")
            return

        print("\n" + "=" * 70)
        print(
            f"{'№':<3} {'Назва':<20} {'Ціна (грн)':<12} {'Кількість':<10} {'Вартість':<12}")
        print("-" * 70)

        total_value = 0
        for i, product in enumerate(products, 1):
            name = product['name'][:19]
            price = product['price']
            quantity = product['quantity']
            value = price * quantity
            total_value += value

            print(f"{i:<3} {name:<20} {price:<12.2f} {quantity:<10} {value:<12.2f}")

        print("=" * 70)
        print(f"Всього товарів: {len(products)}")
        print(f"Загальна вартість: {total_value:.2f} грн")


def main():
    """Демонстрація роботи з XML файлами."""
    print("СИСТЕМА УПРАВЛІННЯ СКЛАДОМ МАГАЗИНУ")
    print("=" * 50)

    # Створюємо менеджер
    manager = XMLProductManager()

    # Читаємо та відображаємо всі продукти
    print("\n1. Усі продукти на складі:")
    manager.display_products()

    # Додаємо новий продукт
    print("\n2. Додавання нового продукту:")
    manager.add_product("Цукор", 22.50, 75)

    # Оновлюємо кількість існуючого продукту
    print("\n3. Оновлення кількості товару:")
    manager.update_quantity("Молоко", 60)

    # Показуємо оновлені дані
    print("\n4. Оновлені дані:")
    manager.display_products()

    # Пошук товарів
    print("\n5. Пошук товарів за назвою 'мол':")
    found_products = manager.search_products("мол")
    if found_products:
        manager.display_products(found_products)
    else:
        print("Товари не знайдено")

    # Показуємо товари з низьким запасом
    print("\n6. Товари з низьким запасом (менше 20 штук):")
    low_stock = manager.get_low_stock_products(20)
    if low_stock:
        manager.display_products(low_stock)
    else:
        print("Всі товари в достатній кількості")

    # Статистика
    print("\n7. Статистика складу:")
    stats = manager.get_statistics()
    if stats:
        for key, value in stats.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

    print("\n" + "=" * 50)
    print("Демонстрація завершена!")


if __name__ == "__main__":
    main()
