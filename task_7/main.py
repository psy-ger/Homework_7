"""
Демонстрація системи відправки повідомлень з адаптерами.

Цей файл показує:
1. Базове використання кожного адаптера окремо
2. Використання MultiMessageSender для відправки через всі сервіси
3. Обробку помилок при відправці
4. Динамічне додавання/видалення адаптерів
"""

import time
from .services import SMSService, EmailService, PushService
from .message_adapters import SMSAdapter, EmailAdapter, PushAdapter, MultiMessageSender


def demonstrate_individual_adapters():
    """Демонстрація роботи кожного адаптера окремо."""
    print("🔹 ДЕМОНСТРАЦІЯ ІНДИВІДУАЛЬНИХ АДАПТЕРІВ")
    print("=" * 50)

    # Створення сервісів
    sms_service = SMSService(reliability=0.9)
    email_service = EmailService(reliability=0.95)
    push_service = PushService(reliability=0.85)

    # Створення адаптерів
    sms_adapter = SMSAdapter(sms_service, "+380123456789")
    email_adapter = EmailAdapter(email_service, "user@example.com")
    push_adapter = PushAdapter(push_service, "device123")

    message = "Привіт! Це тестове повідомлення."

    # Тестування кожного адаптера
    print(f"\n📱 Тестування SMS адаптера...")
    sms_adapter.send_message(message)
    time.sleep(0.5)

    print(f"\n📧 Тестування Email адаптера...")
    email_adapter.send_message(message)
    time.sleep(0.5)

    print(f"\n🔔 Тестування Push адаптера...")
    push_adapter.send_message(message)
    time.sleep(0.5)


def demonstrate_multi_sender():
    """Демонстрація роботи MultiMessageSender."""
    print("\n\n🔹 ДЕМОНСТРАЦІЯ MULTIPLE MESSAGE SENDER")
    print("=" * 50)

    # Створення сервісів з різною надійністю для демонстрації помилок
    # Низька надійність для демонстрації помилок
    sms_service = SMSService(reliability=0.7)
    email_service = EmailService(reliability=0.9)
    # Низька надійність для демонстрації помилок
    push_service = PushService(reliability=0.6)

    # Створення адаптерів
    adapters = [
        SMSAdapter(sms_service, "+380123456789"),
        EmailAdapter(email_service, "user@example.com"),
        PushAdapter(push_service, "device123"),
        SMSAdapter(sms_service, "+380987654321"),  # Додатковий SMS
        EmailAdapter(email_service, "admin@example.com")  # Додатковий Email
    ]

    # Створення системи множинної відправки
    multi_sender = MultiMessageSender(adapters)

    print(f"📋 Активні сервіси: {len(multi_sender.get_active_services())}")
    for service in multi_sender.get_active_services():
        print(f"   • {service}")

    # Відправка повідомлення через всі сервіси
    message = "Важливе оповіщення: Система працює нормально!"
    successful, failed = multi_sender.send_message_to_all(message)

    return multi_sender


def demonstrate_dynamic_management():
    """Демонстрація динамічного управління адаптерами."""
    print("\n\n🔹 ДЕМОНСТРАЦІЯ ДИНАМІЧНОГО УПРАВЛІННЯ")
    print("=" * 50)

    # Створення базової системи
    email_service = EmailService(reliability=1.0)  # Максимальна надійність
    multi_sender = MultiMessageSender([
        EmailAdapter(email_service, "test@example.com")
    ])

    print("Початкова конфігурація:")
    print(f"Активні сервіси: {multi_sender.get_active_services()}")

    # Додавання нових адаптерів
    print("\n➕ Додавання нових адаптерів...")
    sms_service = SMSService(reliability=1.0)
    push_service = PushService(reliability=1.0)

    multi_sender.add_adapter(SMSAdapter(sms_service, "+380111222333"))
    multi_sender.add_adapter(PushAdapter(push_service, "new_device"))

    print(f"Після додавання: {multi_sender.get_active_services()}")

    # Відправка повідомлення
    message = "Тест після додавання нових сервісів"
    successful, failed = multi_sender.send_message_to_all(message)

    # Видалення адаптера
    print(f"\n➖ Видалення адаптера...")
    removed = multi_sender.remove_adapter("Push (new_device)")
    print(f"Адаптер видалено: {removed}")
    print(f"Залишилися сервіси: {multi_sender.get_active_services()}")


def demonstrate_error_handling():
    """Демонстрація обробки помилок."""
    print("\n\n🔹 ДЕМОНСТРАЦІЯ ОБРОБКИ ПОМИЛОК")
    print("=" * 50)

    # Створення сервісів з низькою надійністю
    unreliable_sms = SMSService(reliability=0.2)  # 20% успішності
    unreliable_email = EmailService(reliability=0.3)  # 30% успішності
    unreliable_push = PushService(reliability=0.1)  # 10% успішності

    adapters = [
        SMSAdapter(unreliable_sms, "+380000000001"),
        SMSAdapter(unreliable_sms, "+380000000002"),
        EmailAdapter(unreliable_email, "test1@example.com"),
        EmailAdapter(unreliable_email, "test2@example.com"),
        PushAdapter(unreliable_push, "device001"),
        PushAdapter(unreliable_push, "device002")
    ]

    multi_sender = MultiMessageSender(adapters)

    print("⚠️  Тестування з ненадійними сервісами...")
    message = "Тест обробки помилок"

    # Кілька спроб відправки для демонстрації різних результатів
    for i in range(2):
        print(f"\n--- Спроба {i + 1} ---")
        successful, failed = multi_sender.send_message_to_all(message)
        time.sleep(1)


def main():
    """Головна функція демонстрації."""
    print("🚀 СИСТЕМА ВІДПРАВКИ ПОВІДОМЛЕНЬ З АДАПТЕРАМИ")
    print("=" * 60)
    print("Демонстрація патерну Adapter для уніфікації інтерфейсу відправки повідомлень")
    print("=" * 60)

    try:
        # 1. Демонстрація індивідуальних адаптерів
        demonstrate_individual_adapters()

        # 2. Демонстрація системи множинної відправки
        demonstrate_multi_sender()

        # 3. Демонстрація динамічного управління
        demonstrate_dynamic_management()

        # 4. Демонстрація обробки помилок
        demonstrate_error_handling()

        print("\n\n🎉 ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА!")
        print("=" * 60)
        print("Ключові особливості реалізації:")
        print("✅ Єдиний інтерфейс MessageSender для всіх типів повідомлень")
        print("✅ Надійна обробка помилок для кожного сервісу")
        print("✅ Можливість відправки через декілька сервісів одночасно")
        print("✅ Динамічне додавання/видалення адаптерів")
        print("✅ Детальне логування та звітування")
        print("✅ Симуляція реальних умов з можливими помилками")

    except KeyboardInterrupt:
        print("\n\n⏹️  Демонстрацію перервано користувачем")
    except Exception as e:
        print(f"\n\n❌ Помилка під час демонстрації: {e}")


if __name__ == "__main__":
    main()
