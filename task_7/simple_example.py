"""
Простий приклад використання системи відправки повідомлень з адаптерами.
Цей файл точно відповідає прикладу з завдання.
"""

from task_7.services import SMSService, EmailService, PushService
from task_7.message_adapters import MessageSender, SMSAdapter, EmailAdapter, PushAdapter


def basic_example():
    """Базовий приклад використання відповідно до завдання."""
    print("📝 БАЗОВИЙ ПРИКЛАД ВИКОРИСТАННЯ")
    print("=" * 50)

    # Створення існуючих класів для відправки повідомлень
    sms_service = SMSService()
    email_service = EmailService()
    push_service = PushService()

    # Створення адаптерів
    sms_adapter = SMSAdapter(sms_service, "+380123456789")
    email_adapter = EmailAdapter(email_service, "user@example.com")
    push_adapter = PushAdapter(push_service, "device123")

    # Повідомлення для відправки
    message = "Привіт! Це тестове повідомлення."

    print(f"Відправляємо повідомлення: '{message}'\n")

    # Відправка повідомлень через різні сервіси за допомогою адаптерів
    print("1️⃣ SMS Adapter:")
    sms_adapter.send_message(message)

    print("\n2️⃣ Email Adapter:")
    email_adapter.send_message(message)

    print("\n3️⃣ Push Adapter:")
    push_adapter.send_message(message)

    print("\n✅ Всі повідомлення відправлені через різні сервіси!")
    print("🎯 Результат: Уніфікований процес відправки повідомлень")


def demonstrate_unified_interface():
    """Демонстрація уніфікованого інтерфейсу."""
    print("\n\n🔄 ДЕМОНСТРАЦІЯ УНІФІКОВАНОГО ІНТЕРФЕЙСУ")
    print("=" * 50)

    # Створення сервісів
    sms_service = SMSService()
    email_service = EmailService()
    push_service = PushService()

    # Список адаптерів (всі реалізують MessageSender)
    adapters = [
        SMSAdapter(sms_service, "+380123456789"),
        EmailAdapter(email_service, "user@example.com"),
        PushAdapter(push_service, "device123")
    ]

    message = "Уніфіковане повідомлення через загальний інтерфейс"

    print(f"Відправляємо через загальний інтерфейс MessageSender:")
    print(f"Повідомлення: '{message}'\n")

    # Відправка через єдиний інтерфейс
    for i, adapter in enumerate(adapters, 1):
        print(f"{i}️⃣ {adapter.service_name}:")
        success = adapter.send_message(message)
        print(f"   Результат: {'✅ Успішно' if success else '❌ Помилка'}")

    print("\n🎉 Всі адаптери використовують один інтерфейс MessageSender!")


if __name__ == "__main__":
    print("🚀 СИСТЕМА ВІДПРАВКИ ПОВІДОМЛЕНЬ З АДАПТЕРАМИ")
    print("Реалізація патерну Adapter для уніфікації інтерфейсу")
    print("=" * 60)

    # Запуск базового прикладу
    basic_example()

    # Демонстрація уніфікованого інтерфейсу
    demonstrate_unified_interface()

    print("\n" + "=" * 60)
    print("✅ ЗАВДАННЯ ВИКОНАНО!")
    print("📌 Ключові досягнення:")
    print("   • Створено єдиний інтерфейс MessageSender")
    print("   • Реалізовано адаптери для SMS, Email, Push")
    print("   • Уніфіковано процес відправки повідомлень")
    print("   • Додано обробку помилок для кожного сервісу")
    print("   • Забезпечено можливість роботи через загальний інтерфейс")
