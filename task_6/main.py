"""
Главный файл для демонстрации всех адаптеров.
Задание 6: Реализация паттерна "Адаптер" (Adapter Pattern).
"""

from message_adapters import (
    demonstrate_message_adapters,
    NotificationManager,
    SMSService, EmailService, PushService,
    SMSAdapter, EmailAdapter, PushAdapter
)
from format_adapters import demonstrate_file_converters, FormatConverterManager
import os
import sys
from typing import Dict, Any

# Добавляем текущую директорию в путь для импорта
current_dir = os.path.dirname(__file__)
sys.path.append(current_dir)


def interactive_file_converter():
    """Интерактивная демонстрация конвертера файлов."""
    print("🔄 Интерактивный конвертер файлов")
    print("=" * 40)

    manager = FormatConverterManager()

    # Показываем доступные преобразования
    print("📋 Поддерживаемые преобразования:")
    conversions = manager.get_supported_conversions()
    for i, conversion in enumerate(conversions, 1):
        print(f"   {i}. {conversion}")
    print()

    while True:
        try:
            print("Выберите действие:")
            print("1. Преобразовать CSV → JSON")
            print("2. Преобразовать JSON → CSV")
            print("3. Преобразовать XML → JSON")
            print("4. Автоматическая демонстрация")
            print("0. Вернуться в главное меню")

            choice = input("\nВаш выбор: ").strip()

            if choice == "0":
                break
            elif choice == "4":
                demonstrate_file_converters()
                break
            elif choice in ["1", "2", "3"]:
                base_path = os.path.join(current_dir, "data")

                if choice == "1":
                    input_file = os.path.join(base_path, "test_data.csv")
                    output_file = os.path.join(
                        base_path, "manual_csv_to_json.json")
                    success = manager.convert_file(
                        input_file, output_file, "csv", "json")

                elif choice == "2":
                    # Сначала создаем JSON файл если его нет
                    json_file = os.path.join(
                        base_path, "converted_from_csv.json")
                    if not os.path.exists(json_file):
                        csv_file = os.path.join(base_path, "test_data.csv")
                        manager.convert_file(
                            csv_file, json_file, "csv", "json")

                    output_file = os.path.join(
                        base_path, "manual_json_to_csv.csv")
                    success = manager.convert_file(
                        json_file, output_file, "json", "csv")

                elif choice == "3":
                    input_file = os.path.join(base_path, "test_products.xml")
                    output_file = os.path.join(
                        base_path, "manual_xml_to_json.json")
                    success = manager.convert_file(
                        input_file, output_file, "xml", "json")

                if success:
                    print(f"✅ Преобразование завершено успешно!")
                    print(f"📁 Результат сохранен в: {output_file}")
                else:
                    print("❌ Ошибка при преобразовании")

                input("\nНажмите Enter для продолжения...")
            else:
                print("❌ Неверный выбор. Попробуйте снова.")

        except KeyboardInterrupt:
            print("\n👋 Выход из конвертера файлов")
            break
        except Exception as e:
            print(f"❌ Ошибка: {e}")


def interactive_message_sender():
    """Интерактивная демонстрация отправки сообщений."""
    print("📬 Интерактивная отправка сообщений")
    print("=" * 42)

    # Создаем сервисы и адаптеры
    sms_service = SMSService()
    email_service = EmailService()
    push_service = PushService()

    sms_adapter = SMSAdapter(sms_service, "+380991234567")
    email_adapter = EmailAdapter(email_service, "user@example.com")
    push_adapter = PushAdapter(push_service, "device_12345")

    # Создаем менеджер
    manager = NotificationManager()
    manager.add_sender(sms_adapter, "SMS")
    manager.add_sender(email_adapter, "Email")
    manager.add_sender(push_adapter, "Push")

    while True:
        try:
            print("\nВыберите действие:")
            print("1. Отправить сообщение через все каналы")
            print("2. Отправить SMS")
            print("3. Отправить Email")
            print("4. Отправить Push-уведомление")
            print("5. Показать статистику")
            print("6. Автоматическая демонстрация")
            print("0. Вернуться в главное меню")

            choice = input("\nВаш выбор: ").strip()

            if choice == "0":
                break
            elif choice == "6":
                demonstrate_message_adapters()
                break
            elif choice == "5":
                stats = manager.get_statistics()
                print(f"\n📊 Статистика:")
                print(f"   • Каналов: {stats['total_senders']}")
                print(f"   • Отправлено: {stats['total_sent']}")
                print(
                    f"   • Доступные каналы: {', '.join(stats['available_channels'])}")
            elif choice in ["1", "2", "3", "4"]:
                message = input("Введите сообщение: ").strip()
                if not message:
                    print("❌ Сообщение не может быть пустым")
                    continue

                if choice == "1":
                    print("\n📢 Отправка через все каналы...")
                    results = manager.broadcast_message(message)
                    print("Результаты:")
                    for channel, success in results.items():
                        status = "✅" if success else "❌"
                        print(f"   {status} {channel}")

                elif choice == "2":
                    success = manager.send_to_specific_channel(message, "SMS")
                    print(f"SMS: {'✅ Отправлено' if success else '❌ Ошибка'}")

                elif choice == "3":
                    success = manager.send_to_specific_channel(
                        message, "Email")
                    print(f"Email: {'✅ Отправлен' if success else '❌ Ошибка'}")

                elif choice == "4":
                    success = manager.send_to_specific_channel(message, "Push")
                    print(f"Push: {'✅ Отправлено' if success else '❌ Ошибка'}")
            else:
                print("❌ Неверный выбор. Попробуйте снова.")

        except KeyboardInterrupt:
            print("\n👋 Выход из отправителя сообщений")
            break
        except Exception as e:
            print(f"❌ Ошибка: {e}")


def show_adapter_pattern_info():
    """Показать информацию о паттерне Адаптер."""
    print("🔍 Паттерн проектирования «Адаптер» (Adapter Pattern)")
    print("=" * 60)
    print()
    print("📖 ОПИСАНИЕ:")
    print("   Паттерн Адаптер позволяет объектам с несовместимыми интерфейсами")
    print("   работать вместе. Он действует как мост между двумя несовместимыми")
    print("   интерфейсами.")
    print()
    print("🎯 ЦЕЛЬ:")
    print("   • Обеспечить совместимость между классами с разными интерфейсами")
    print("   • Переиспользовать существующий код без его изменения")
    print("   • Унифицировать работу с различными сервисами")
    print()
    print("⚙️ КОМПОНЕНТЫ:")
    print("   • Target (Цель) - интерфейс, который ожидает клиент")
    print("   • Adaptee (Адаптируемый) - существующий класс с несовместимым интерфейсом")
    print("   • Adapter (Адаптер) - класс, который адаптирует Adaptee к Target")
    print("   • Client (Клиент) - использует Target интерфейс")
    print()
    print("✅ ПРЕИМУЩЕСТВА:")
    print("   • Разделение бизнес-логики от логики преобразования интерфейсов")
    print("   • Возможность работать с legacy кодом")
    print("   • Соответствие принципу открытости/закрытости")
    print()
    print("📋 РЕАЛИЗАЦИИ В ЭТОМ ПРОЕКТЕ:")
    print("   1. Адаптеры форматов файлов:")
    print("      • CSVToJSONAdapter - CSV → JSON")
    print("      • JSONToCSVAdapter - JSON → CSV")
    print("      • XMLToJSONAdapter - XML → JSON")
    print()
    print("   2. Адаптеры для отправки сообщений:")
    print("      • SMSAdapter - унифицирует SMSService")
    print("      • EmailAdapter - унифицирует EmailService")
    print("      • PushAdapter - унифицирует PushService")
    print()
    input("Нажмите Enter для продолжения...")


def main():
    """Главная функция с интерактивным меню."""
    while True:
        try:
            print("\n" + "=" * 60)
            print("🎯 ЗАДАНИЕ 6: ПАТТЕРН АДАПТЕР (ADAPTER PATTERN)")
            print("=" * 60)
            print()
            print("Выберите демонстрацию:")
            print()
            print("1. 🔄 Адаптеры для преобразования форматов файлов")
            print("   (CSV ↔ JSON, XML → JSON)")
            print()
            print("2. 📬 Адаптеры для отправки сообщений")
            print("   (SMS, Email, Push - унифицированный интерфейс)")
            print()
            print("3. 🔍 Информация о паттерне Адаптер")
            print()
            print("4. 🚀 Автоматическая демонстрация всех адаптеров")
            print()
            print("0. 👋 Выход")
            print()

            choice = input("Ваш выбор: ").strip()

            if choice == "0":
                print("\n👋 До свидания!")
                break
            elif choice == "1":
                interactive_file_converter()
            elif choice == "2":
                interactive_message_sender()
            elif choice == "3":
                show_adapter_pattern_info()
            elif choice == "4":
                print("\n🚀 Запуск автоматической демонстрации...")
                print("\n" + "🔄" + " ДЕМОНСТРАЦИЯ АДАПТЕРОВ ФОРМАТОВ " + "🔄")
                print("=" * 60)
                demonstrate_file_converters()

                print("\n\n" + "📬" + " ДЕМОНСТРАЦИЯ АДАПТЕРОВ СООБЩЕНИЙ " + "📬")
                print("=" * 60)
                demonstrate_message_adapters()

                input("\nНажмите Enter для возврата в главное меню...")
            else:
                print("❌ Неверный выбор. Попробуйте снова.")

        except KeyboardInterrupt:
            print("\n\n👋 Программа завершена пользователем.")
            break
        except Exception as e:
            print(f"\n❌ Произошла ошибка: {e}")
            input("Нажмите Enter для продолжения...")


if __name__ == "__main__":
    main()
