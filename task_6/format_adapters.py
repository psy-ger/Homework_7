"""
Адаптеры для преобразования между различными форматами данных.
Реализация паттерна "Адаптер" (Adapter Pattern).
"""

import csv
import json
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod
from typing import List, Dict, Any
import os


class FileConverter(ABC):
    """Абстрактный базовый класс для конвертеров файлов."""

    @abstractmethod
    def convert(self, input_file: str, output_file: str) -> bool:
        """Преобразовать файл из одного формата в другой."""
        pass


class CSVToJSONAdapter(FileConverter):
    """Адаптер для преобразования CSV файлов в JSON."""

    def convert(self, input_file: str, output_file: str) -> bool:
        """
        Преобразовать CSV файл в JSON.

        Args:
            input_file (str): Путь к входному CSV файлу
            output_file (str): Путь к выходному JSON файлу

        Returns:
            bool: True если преобразование успешно, False в противном случае
        """
        try:
            if not os.path.exists(input_file):
                raise FileNotFoundError(f"Файл {input_file} не найден")

            data = []
            with open(input_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)

            with open(output_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(data, jsonfile, ensure_ascii=False, indent=2)

            print(f"✅ CSV файл успешно преобразован в JSON: {output_file}")
            return True

        except Exception as e:
            print(f"❌ Ошибка преобразования CSV в JSON: {e}")
            return False


class JSONToCSVAdapter(FileConverter):
    """Адаптер для преобразования JSON файлов в CSV."""

    def convert(self, input_file: str, output_file: str) -> bool:
        """
        Преобразовать JSON файл в CSV.

        Args:
            input_file (str): Путь к входному JSON файлу
            output_file (str): Путь к выходному CSV файлу

        Returns:
            bool: True если преобразование успешно, False в противном случае
        """
        try:
            if not os.path.exists(input_file):
                raise FileNotFoundError(f"Файл {input_file} не найден")

            with open(input_file, 'r', encoding='utf-8') as jsonfile:
                data = json.load(jsonfile)

            if not data:
                raise ValueError(
                    "JSON файл пуст или содержит некорректные данные")

            # Получаем заголовки из первого элемента
            if isinstance(data, list) and len(data) > 0:
                headers = list(data[0].keys())
            else:
                raise ValueError("JSON должен содержать массив объектов")

            with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)

            print(f"✅ JSON файл успешно преобразован в CSV: {output_file}")
            return True

        except Exception as e:
            print(f"❌ Ошибка преобразования JSON в CSV: {e}")
            return False


class XMLToJSONAdapter(FileConverter):
    """Адаптер для преобразования XML файлов в JSON."""

    def convert(self, input_file: str, output_file: str) -> bool:
        """
        Преобразовать XML файл в JSON.

        Args:
            input_file (str): Путь к входному XML файлу
            output_file (str): Путь к выходному JSON файлу

        Returns:
            bool: True если преобразование успешно, False в противном случае
        """
        try:
            if not os.path.exists(input_file):
                raise FileNotFoundError(f"Файл {input_file} не найден")

            tree = ET.parse(input_file)
            root = tree.getroot()

            # Преобразуем XML в структуру данных Python
            data = self._xml_to_dict(root)

            with open(output_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(data, jsonfile, ensure_ascii=False, indent=2)

            print(f"✅ XML файл успешно преобразован в JSON: {output_file}")
            return True

        except Exception as e:
            print(f"❌ Ошибка преобразования XML в JSON: {e}")
            return False

    def _xml_to_dict(self, element) -> Dict[str, Any]:
        """
        Рекурсивно преобразует XML элемент в словарь.

        Args:
            element: XML элемент

        Returns:
            Dict[str, Any]: Словарь представляющий XML структуру
        """
        result = {}

        # Обрабатываем атрибуты
        if element.attrib:
            result['@attributes'] = element.attrib

        # Обрабатываем текстовое содержимое
        if element.text and element.text.strip():
            if len(element) == 0:  # Листовой элемент
                return element.text.strip()
            else:
                result['#text'] = element.text.strip()

        # Обрабатываем дочерние элементы
        children = {}
        for child in element:
            child_data = self._xml_to_dict(child)

            if child.tag in children:
                # Если элемент уже существует, создаем массив
                if not isinstance(children[child.tag], list):
                    children[child.tag] = [children[child.tag]]
                children[child.tag].append(child_data)
            else:
                children[child.tag] = child_data

        if children:
            result.update(children)

        # Если результат содержит только один ключ, возвращаем его значение
        if len(result) == 1 and '#text' not in result:
            return list(result.values())[0]

        return result if result else None


class FormatConverterManager:
    """Менеджер для управления различными конвертерами файлов."""

    def __init__(self):
        self.converters = {
            ('csv', 'json'): CSVToJSONAdapter(),
            ('json', 'csv'): JSONToCSVAdapter(),
            ('xml', 'json'): XMLToJSONAdapter(),
        }

    def convert_file(self, input_file: str, output_file: str,
                     from_format: str, to_format: str) -> bool:
        """
        Преобразовать файл используя подходящий адаптер.

        Args:
            input_file (str): Путь к входному файлу
            output_file (str): Путь к выходному файлу
            from_format (str): Исходный формат ('csv', 'json', 'xml')
            to_format (str): Целевой формат ('csv', 'json', 'xml')

        Returns:
            bool: True если преобразование успешно, False в противном случае
        """
        converter_key = (from_format.lower(), to_format.lower())

        if converter_key not in self.converters:
            print(
                f"❌ Преобразование из {from_format} в {to_format} не поддерживается")
            return False

        converter = self.converters[converter_key]
        return converter.convert(input_file, output_file)

    def get_supported_conversions(self) -> List[str]:
        """Получить список поддерживаемых преобразований."""
        conversions = []
        for (from_format, to_format) in self.converters.keys():
            conversions.append(f"{from_format.upper()} → {to_format.upper()}")
        return conversions


def demonstrate_file_converters():
    """Демонстрация работы адаптеров для преобразования файлов."""
    print("🔄 Демонстрация адаптеров для преобразования форматов файлов")
    print("=" * 60)

    manager = FormatConverterManager()

    print("📋 Поддерживаемые преобразования:")
    for conversion in manager.get_supported_conversions():
        print(f"   • {conversion}")
    print()

    # Пути к файлам
    base_path = os.path.dirname(__file__)
    data_path = os.path.join(base_path, "data")

    csv_file = os.path.join(data_path, "test_data.csv")
    xml_file = os.path.join(data_path, "test_products.xml")

    # Создаем выходные файлы
    csv_to_json = os.path.join(data_path, "converted_from_csv.json")
    json_to_csv = os.path.join(data_path, "converted_from_json.csv")
    xml_to_json = os.path.join(data_path, "converted_from_xml.json")

    # 1. CSV → JSON
    print("1. Преобразование CSV → JSON")
    success = manager.convert_file(csv_file, csv_to_json, 'csv', 'json')
    if success:
        print(f"   Результат сохранен в: {csv_to_json}")
    print()

    # 2. JSON → CSV (используем созданный JSON файл)
    print("2. Преобразование JSON → CSV")
    if success:
        success = manager.convert_file(csv_to_json, json_to_csv, 'json', 'csv')
        if success:
            print(f"   Результат сохранен в: {json_to_csv}")
    print()

    # 3. XML → JSON
    print("3. Преобразование XML → JSON")
    success = manager.convert_file(xml_file, xml_to_json, 'xml', 'json')
    if success:
        print(f"   Результат сохранен в: {xml_to_json}")
    print()

    print("✨ Демонстрация завершена!")


if __name__ == "__main__":
    demonstrate_file_converters()
