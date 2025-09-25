"""
Система отправки сообщений с использованием паттерна "Адаптер".
Унифицированный интерфейс для различных каналов отправки сообщений.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Optional


class MessageSender(ABC):
    """Универсальный интерфейс для отправки сообщений."""

    @abstractmethod
    def send_message(self, message: str) -> bool:
        """
        Отправить сообщение.

        Args:
            message (str): Текст сообщения для отправки

        Returns:
            bool: True если сообщение отправлено успешно, False в противном случае
        """
        pass


# ===== СУЩЕСТВУЮЩИЕ СЕРВИСЫ (с различными интерфейсами) =====

class SMSService:
    """Существующий сервис для отправки SMS сообщений."""

    def __init__(self, api_key: str = "demo_sms_key"):
        self.api_key = api_key
        self.sent_messages = []

    def send_sms(self, phone_number: str, message: str) -> Dict[str, any]:
        """
        Отправить SMS сообщение.

        Args:
            phone_number (str): Номер телефона получателя
            message (str): Текст SMS сообщения

        Returns:
            Dict[str, any]: Результат отправки SMS
        """
        # Симуляция отправки SMS
        result = {
            "status": "success",
            "message_id": f"sms_{len(self.sent_messages) + 1}",
            "phone": phone_number,
            "text": message,
            "timestamp": datetime.now().isoformat(),
            "cost": len(message) * 0.05  # 5 копеек за символ
        }

        self.sent_messages.append(result)
        print(f"📱 SMS отправлено на {phone_number}: {message}")
        return result

    def get_sent_messages(self) -> List[Dict]:
        """Получить список отправленных SMS."""
        return self.sent_messages


class EmailService:
    """Существующий сервис для отправки Email сообщений."""

    def __init__(self, smtp_server: str = "demo.smtp.com", port: int = 587):
        self.smtp_server = smtp_server
        self.port = port
        self.sent_emails = []

    def send_email(self, email_address: str, message: str,
                   subject: str = "Notification") -> Dict[str, any]:
        """
        Отправить Email сообщение.

        Args:
            email_address (str): Email адрес получателя
            message (str): Текст сообщения
            subject (str): Тема письма

        Returns:
            Dict[str, any]: Результат отправки Email
        """
        # Симуляция отправки Email
        result = {
            "status": "delivered",
            "email_id": f"email_{len(self.sent_emails) + 1}",
            "to": email_address,
            "subject": subject,
            "body": message,
            "timestamp": datetime.now().isoformat(),
            "size_kb": len(message) / 1024
        }

        self.sent_emails.append(result)
        print(f"📧 Email отправлен на {email_address}: {subject}")
        return result

    def get_sent_emails(self) -> List[Dict]:
        """Получить список отправленных Email."""
        return self.sent_emails


class PushService:
    """Существующий сервис для отправки Push-уведомлений."""

    def __init__(self, app_id: str = "demo_app_123"):
        self.app_id = app_id
        self.sent_pushes = []

    def send_push(self, device_id: str, message: str,
                  title: str = "Уведомление") -> Dict[str, any]:
        """
        Отправить Push-уведомление.

        Args:
            device_id (str): ID устройства получателя
            message (str): Текст уведомления
            title (str): Заголовок уведомления

        Returns:
            Dict[str, any]: Результат отправки Push-уведомления
        """
        # Симуляция отправки Push-уведомления
        result = {
            "status": "pushed",
            "notification_id": f"push_{len(self.sent_pushes) + 1}",
            "device_id": device_id,
            "title": title,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "priority": "normal"
        }

        self.sent_pushes.append(result)
        print(
            f"🔔 Push-уведомление отправлено на устройство {device_id}: {title}")
        return result

    def get_sent_pushes(self) -> List[Dict]:
        """Получить список отправленных Push-уведомлений."""
        return self.sent_pushes


# ===== АДАПТЕРЫ ДЛЯ УНИФИКАЦИИ ИНТЕРФЕЙСОВ =====

class SMSAdapter(MessageSender):
    """Адаптер для SMS сервиса."""

    def __init__(self, sms_service: SMSService, phone_number: str):
        """
        Инициализация SMS адаптера.

        Args:
            sms_service (SMSService): Экземпляр SMS сервиса
            phone_number (str): Номер телефона для отправки
        """
        self.sms_service = sms_service
        self.phone_number = phone_number

    def send_message(self, message: str) -> bool:
        """Отправить сообщение через SMS."""
        try:
            result = self.sms_service.send_sms(self.phone_number, message)
            return result.get("status") == "success"
        except Exception as e:
            print(f"❌ Ошибка отправки SMS: {e}")
            return False


class EmailAdapter(MessageSender):
    """Адаптер для Email сервиса."""

    def __init__(self, email_service: EmailService, email_address: str,
                 subject: str = "Уведомление"):
        """
        Инициализация Email адаптера.

        Args:
            email_service (EmailService): Экземпляр Email сервиса
            email_address (str): Email адрес для отправки
            subject (str): Тема письма
        """
        self.email_service = email_service
        self.email_address = email_address
        self.subject = subject

    def send_message(self, message: str) -> bool:
        """Отправить сообщение через Email."""
        try:
            result = self.email_service.send_email(
                self.email_address, message, self.subject
            )
            return result.get("status") == "delivered"
        except Exception as e:
            print(f"❌ Ошибка отправки Email: {e}")
            return False


class PushAdapter(MessageSender):
    """Адаптер для Push сервиса."""

    def __init__(self, push_service: PushService, device_id: str,
                 title: str = "Уведомление"):
        """
        Инициализация Push адаптера.

        Args:
            push_service (PushService): Экземпляр Push сервиса
            device_id (str): ID устройства для отправки
            title (str): Заголовок уведомления
        """
        self.push_service = push_service
        self.device_id = device_id
        self.title = title

    def send_message(self, message: str) -> bool:
        """Отправить сообщение через Push-уведомление."""
        try:
            result = self.push_service.send_push(
                self.device_id, message, self.title)
            return result.get("status") == "pushed"
        except Exception as e:
            print(f"❌ Ошибка отправки Push: {e}")
            return False


# ===== МЕНЕДЖЕР ДЛЯ УПРАВЛЕНИЯ АДАПТЕРАМИ =====

class NotificationManager:
    """Менеджер для управления различными каналами отправки сообщений."""

    def __init__(self):
        self.senders: List[MessageSender] = []
        self.sent_count = 0

    def add_sender(self, sender: MessageSender, name: str = None):
        """
        Добавить отправителя сообщений.

        Args:
            sender (MessageSender): Адаптер отправителя
            name (str): Имя отправителя для идентификации
        """
        # Добавляем имя как атрибут для удобства
        if name:
            sender._name = name
        self.senders.append(sender)

    def broadcast_message(self, message: str) -> Dict[str, bool]:
        """
        Отправить сообщение через все зарегистрированные каналы.

        Args:
            message (str): Сообщение для отправки

        Returns:
            Dict[str, bool]: Результаты отправки по каналам
        """
        results = {}

        for i, sender in enumerate(self.senders):
            sender_name = getattr(sender, '_name', f"Sender_{i+1}")
            success = sender.send_message(message)
            results[sender_name] = success

            if success:
                self.sent_count += 1

        return results

    def send_to_specific_channel(self, message: str, channel_name: str) -> bool:
        """
        Отправить сообщение через конкретный канал.

        Args:
            message (str): Сообщение для отправки
            channel_name (str): Имя канала

        Returns:
            bool: Результат отправки
        """
        for sender in self.senders:
            if getattr(sender, '_name', None) == channel_name:
                success = sender.send_message(message)
                if success:
                    self.sent_count += 1
                return success

        print(f"❌ Канал '{channel_name}' не найден")
        return False

    def get_statistics(self) -> Dict[str, any]:
        """Получить статистику отправки сообщений."""
        return {
            "total_senders": len(self.senders),
            "total_sent": self.sent_count,
            "available_channels": [
                getattr(sender, '_name', f"Sender_{i+1}")
                for i, sender in enumerate(self.senders)
            ]
        }


def demonstrate_message_adapters():
    """Демонстрация работы адаптеров для отправки сообщений."""
    print("📬 Демонстрация адаптеров для отправки сообщений")
    print("=" * 55)

    # Создаем существующие сервисы
    sms_service = SMSService()
    email_service = EmailService()
    push_service = PushService()

    # Создаем адаптеры с унифицированным интерфейсом
    sms_adapter = SMSAdapter(sms_service, "+380991234567")
    email_adapter = EmailAdapter(
        email_service, "user@example.com", "Важное уведомление")
    push_adapter = PushAdapter(push_service, "device_12345", "Система")

    # Создаем менеджер уведомлений
    notification_manager = NotificationManager()
    notification_manager.add_sender(sms_adapter, "SMS")
    notification_manager.add_sender(email_adapter, "Email")
    notification_manager.add_sender(push_adapter, "Push")

    print("📋 Зарегистрированные каналы:")
    stats = notification_manager.get_statistics()
    for channel in stats["available_channels"]:
        print(f"   • {channel}")
    print()

    # 1. Отправка через все каналы
    print("1. 📢 Массовая отправка через все каналы:")
    message1 = "Важное системное уведомление: обновление доступно!"
    results = notification_manager.broadcast_message(message1)

    print("   Результаты отправки:")
    for channel, success in results.items():
        status = "✅ Успешно" if success else "❌ Ошибка"
        print(f"     {channel}: {status}")
    print()

    # 2. Отправка через конкретный канал
    print("2. 🎯 Отправка через конкретный канал (Email):")
    message2 = "Персональное уведомление для email подписчика"
    success = notification_manager.send_to_specific_channel(message2, "Email")
    print(f"   Результат: {'✅ Успешно' if success else '❌ Ошибка'}")
    print()

    # 3. Использование адаптеров напрямую
    print("3. 🔗 Прямое использование адаптеров:")

    print("   SMS Адаптер:")
    sms_adapter.send_message("Прямое SMS сообщение")

    print("   Push Адаптер:")
    push_adapter.send_message("Прямое Push уведомление")
    print()

    # 4. Статистика
    print("4. 📊 Финальная статистика:")
    final_stats = notification_manager.get_statistics()
    print(f"   • Всего каналов: {final_stats['total_senders']}")
    print(f"   • Отправлено сообщений: {final_stats['total_sent']}")
    print()

    # 5. Детальная информация по сервисам
    print("5. 📜 История отправленных сообщений:")

    print("   SMS сообщения:")
    for sms in sms_service.get_sent_messages():
        print(
            f"     • {sms['phone']}: {sms['text']} (ID: {sms['message_id']})")

    print("   Email сообщения:")
    for email in email_service.get_sent_emails():
        print(
            f"     • {email['to']}: {email['subject']} (ID: {email['email_id']})")

    print("   Push уведомления:")
    for push in push_service.get_sent_pushes():
        print(
            f"     • {push['device_id']}: {push['title']} (ID: {push['notification_id']})")

    print("\n✨ Демонстрация завершена!")


if __name__ == "__main__":
    demonstrate_message_adapters()
