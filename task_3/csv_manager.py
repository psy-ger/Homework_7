"""
Модуль для роботи з CSV файлами студентів.
Забезпечує функціональність читання, запису та аналізу даних.
"""

import csv
import os
import shutil
from datetime import datetime
from typing import List, Dict, Tuple, Optional


class CSVStudentManager:
    """Клас для управління даними студентів у CSV форматі."""

    def __init__(self, csv_file: str = "students.csv"):
        """
        Ініціалізує менеджер CSV файлів.

        Args:
            csv_file (str): Шлях до CSV файлу
        """
        self.csv_file = csv_file
        self.backup_dir = "data"

        # Створюємо папку для резервних копій
        os.makedirs(self.backup_dir, exist_ok=True)

        # Створюємо файл, якщо його не існує
        if not os.path.exists(csv_file):
            self.create_initial_file()

    def create_initial_file(self):
        """Створює початковий CSV файл з заголовками."""
        with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Ім'я", "Вік", "Оцінка"])
        print(f"Створено новий CSV файл: {self.csv_file}")

    def backup_file(self):
        """Створює резервну копію поточного CSV файлу."""
        if os.path.exists(self.csv_file):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"students_backup_{timestamp}.csv"
            backup_path = os.path.join(self.backup_dir, backup_name)
            shutil.copy2(self.csv_file, backup_path)
            print(f"Створено резервну копію: {backup_path}")
            return backup_path
        return None

    def read_students(self) -> List[Dict[str, str]]:
        """
        Читає всіх студентів з CSV файлу.

        Returns:
            List[Dict[str, str]]: Список словників з даними студентів
        """
        students = []

        try:
            with open(self.csv_file, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Конвертуємо вік та оцінку в числа для зручності
                    try:
                        row['Вік'] = int(row['Вік'])
                        row['Оцінка'] = float(row['Оцінка'])
                        students.append(row)
                    except ValueError as e:
                        print(f"Помилка конвертації даних у рядку {row}: {e}")
                        continue

        except FileNotFoundError:
            print(f"Файл {self.csv_file} не знайдено!")
        except Exception as e:
            print(f"Помилка читання файлу: {e}")

        return students

    def write_students(self, students: List[Dict[str, str]]):
        """
        Записує список студентів у CSV файл.

        Args:
            students (List[Dict[str, str]]): Список студентів для запису
        """
        try:
            with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
                fieldnames = ["Ім'я", "Вік", "Оцінка"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(students)
            print(f"Дані успішно записано у файл {self.csv_file}")

        except Exception as e:
            print(f"Помилка запису файлу: {e}")

    def add_student(self, name: str, age: int, grade: float):
        """
        Додає нового студента до CSV файлу.

        Args:
            name (str): Ім'я студента
            age (int): Вік студента
            grade (float): Оцінка студента
        """
        try:
            # Створюємо резервну копію перед змінами
            self.backup_file()

            with open(self.csv_file, 'a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow([name, age, grade])

            print(
                f"Студента {name} (вік: {age}, оцінка: {grade}) додано до файлу")

        except Exception as e:
            print(f"Помилка додавання студента: {e}")

    def calculate_average_grade(self) -> Optional[float]:
        """
        Обчислює середню оцінку всіх студентів.

        Returns:
            Optional[float]: Середня оцінка або None, якщо немає даних
        """
        students = self.read_students()

        if not students:
            print("Немає даних для обчислення середньої оцінки")
            return None

        grades = [student['Оцінка'] for student in students]
        average = sum(grades) / len(grades)

        return round(average, 2)

    def get_statistics(self) -> Dict[str, float]:
        """
        Отримує детальну статистику по оцінках.

        Returns:
            Dict[str, float]: Словник зі статистикою
        """
        students = self.read_students()

        if not students:
            return {}

        grades = [student['Оцінка'] for student in students]
        ages = [student['Вік'] for student in students]

        stats = {
            'кількість_студентів': len(students),
            'середня_оцінка': round(sum(grades) / len(grades), 2),
            'мінімальна_оцінка': min(grades),
            'максимальна_оцінка': max(grades),
            'середній_вік': round(sum(ages) / len(ages), 2),
            'мінімальний_вік': min(ages),
            'максимальний_вік': max(ages)
        }

        return stats

    def filter_students(self, min_grade: float = None, max_grade: float = None,
                        min_age: int = None, max_age: int = None) -> List[Dict[str, str]]:
        """
        Фільтрує студентів за критеріями.

        Args:
            min_grade (float, optional): Мінімальна оцінка
            max_grade (float, optional): Максимальна оцінка
            min_age (int, optional): Мінімальний вік
            max_age (int, optional): Максимальний вік

        Returns:
            List[Dict[str, str]]: Відфільтровані студенти
        """
        students = self.read_students()
        filtered = []

        for student in students:
            # Перевіряємо всі критерії
            if min_grade is not None and student['Оцінка'] < min_grade:
                continue
            if max_grade is not None and student['Оцінка'] > max_grade:
                continue
            if min_age is not None and student['Вік'] < min_age:
                continue
            if max_age is not None and student['Вік'] > max_age:
                continue

            filtered.append(student)

        return filtered

    def display_students(self, students: List[Dict[str, str]] = None):
        """
        Виводить дані студентів у форматованому вигляді.

        Args:
            students (List[Dict[str, str]], optional): Список студентів для виводу
        """
        if students is None:
            students = self.read_students()

        if not students:
            print("Немає даних для відображення")
            return

        print("\n" + "=" * 50)
        print(f"{'№':<3} {'Ім\'я':<15} {'Вік':<5} {'Оцінка':<8}")
        print("-" * 50)

        for i, student in enumerate(students, 1):
            name = student["Ім'я"]
            age = student["Вік"]
            grade = student["Оцінка"]
            print(f"{i:<3} {name:<15} {age:<5} {grade:<8}")

        print("=" * 50)
        print(f"Всього студентів: {len(students)}")


def main():
    """Демонстрація роботи з CSV файлами."""
    print("СИСТЕМА УПРАВЛІННЯ ДАНИМИ СТУДЕНТІВ")
    print("=" * 50)

    # Створюємо менеджер
    manager = CSVStudentManager()

    # Читаємо та відображаємо поточних студентів
    print("\n1. Поточні студенти:")
    manager.display_students()

    # Обчислюємо середню оцінку
    print("\n2. Середня оцінка:")
    avg_grade = manager.calculate_average_grade()
    if avg_grade:
        print(f"Середня оцінка всіх студентів: {avg_grade}")

    # Показуємо детальну статистику
    print("\n3. Детальна статистика:")
    stats = manager.get_statistics()
    if stats:
        for key, value in stats.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

    # Додаємо нового студента
    print("\n4. Додавання нового студента:")
    manager.add_student("Олена", 23, 92)

    # Показуємо оновлені дані
    print("\n5. Оновлені дані:")
    manager.display_students()

    # Фільтруємо студентів
    print("\n6. Студенти з оцінкою вище 87:")
    high_achievers = manager.filter_students(min_grade=87)
    manager.display_students(high_achievers)

    print("\n" + "=" * 50)
    print("Демонстрація завершена!")


if __name__ == "__main__":
    main()
