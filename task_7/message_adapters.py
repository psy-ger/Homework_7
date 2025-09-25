"""
Адаптери для уніфікації інтерфейсу відправки повідомлень.
Реалізують патерн Adapter для забезпечення єдиного інтерфейсу MessageSender.
"""

from abc import ABC, abstractmethod
from typing import List, Tuple
import logging
from .services import SMSService, EmailService, PushService, MessageServiceError


# Налаштування логування
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class MessageSender(ABC):
    """
    Абстрактний базовий клас для відправки повідомлень.
    Визначає єдиний інтерфейс для всіх типів повідомлень.
    """

    @abstractmethod
    def send_message(self, message: str) -> bool:
        """
        Відправляє повідомлення.

        Args:
            message (str): Текст повідомлення

        Returns:
            bool: True якщо повідомлення успішно відправлено, False інакше
        """
        pass

    @property
    @abstractmethod
    def service_name(self) -> str:
        """Повертає назву сервісу."""
        pass


class SMSAdapter(MessageSender):
    """Адаптер для SMS сервісу."""

    def __init__(self, sms_service: SMSService, phone_number: str):
        """
        Ініціалізація SMS адаптера.

        Args:
            sms_service (SMSService): Екземпляр SMS сервісу
            phone_number (str): Номер телефону для відправки
        """
        self.sms_service = sms_service
        self.phone_number = phone_number

    def send_message(self, message: str) -> bool:
        """
        Відправляє SMS повідомлення.

        Args:
            message (str): Текст повідомлення

        Returns:
            bool: True якщо SMS успішно відправлено, False інакше
        """
        try:
            self.sms_service.send_sms(self.phone_number, message)
            logger.info(f"SMS успішно відправлено на {self.phone_number}")
            return True
        except MessageServiceError as e:
            logger.error(f"Помилка відправки SMS на {self.phone_number}: {e}")
            return False
        except Exception as e:
            logger.error(f"Неочікувана помилка при відправці SMS: {e}")
            return False

    @property
    def service_name(self) -> str:
        return f"SMS ({self.phone_number})"


class EmailAdapter(MessageSender):
    """Адаптер для Email сервісу."""

    def __init__(self, email_service: EmailService, email_address: str):
        """
        Ініціалізація Email адаптера.

        Args:
            email_service (EmailService): Екземпляр Email сервісу
            email_address (str): Email адреса для відправки
        """
        self.email_service = email_service
        self.email_address = email_address

    def send_message(self, message: str) -> bool:
        """
        Відправляє Email повідомлення.

        Args:
            message (str): Текст повідомлення

        Returns:
            bool: True якщо Email успішно відправлено, False інакше
        """
        try:
            self.email_service.send_email(self.email_address, message)
            logger.info(f"Email успішно відправлено на {self.email_address}")
            return True
        except MessageServiceError as e:
            logger.error(
                f"Помилка відправки Email на {self.email_address}: {e}")
            return False
        except Exception as e:
            logger.error(f"Неочікувана помилка при відправці Email: {e}")
            return False

    @property
    def service_name(self) -> str:
        return f"Email ({self.email_address})"


class PushAdapter(MessageSender):
    """Адаптер для Push-повідомлень сервісу."""

    def __init__(self, push_service: PushService, device_id: str):
        """
        Ініціалізація Push адаптера.

        Args:
            push_service (PushService): Екземпляр Push сервісу
            device_id (str): Ідентифікатор пристрою
        """
        self.push_service = push_service
        self.device_id = device_id

    def send_message(self, message: str) -> bool:
        """
        Відправляє Push-повідомлення.

        Args:
            message (str): Текст повідомлення

        Returns:
            bool: True якщо Push успішно відправлено, False інакше
        """
        try:
            self.push_service.send_push(self.device_id, message)
            logger.info(
                f"Push успішно відправлено на пристрій {self.device_id}")
            return True
        except MessageServiceError as e:
            logger.error(
                f"Помилка відправки Push на пристрій {self.device_id}: {e}")
            return False
        except Exception as e:
            logger.error(f"Неочікувана помилка при відправці Push: {e}")
            return False

    @property
    def service_name(self) -> str:
        return f"Push ({self.device_id})"


class MultiMessageSender:
    """
    Система для відправки повідомлень через декілька сервісів одночасно.
    Обробляє помилки кожного сервісу незалежно.
    """

    def __init__(self, adapters: List[MessageSender]):
        """
        Ініціалізація системи множинної відправки.

        Args:
            adapters (List[MessageSender]): Список адаптерів для відправки
        """
        self.adapters = adapters

    def send_message_to_all(self, message: str) -> Tuple[List[str], List[str]]:
        """
        Відправляє повідомлення через всі доступні сервіси.

        Args:
            message (str): Текст повідомлення

        Returns:
            Tuple[List[str], List[str]]: (успішні_сервіси, невдалі_сервіси)
        """
        successful_services = []
        failed_services = []

        logger.info(
            f"Починаємо відправку повідомлення через {len(self.adapters)} сервісів")
        print(f"\n🚀 Відправка повідомлення: '{message}'")
        print("-" * 60)

        for adapter in self.adapters:
            print(f"\nСпроба відправки через {adapter.service_name}...")

            if adapter.send_message(message):
                successful_services.append(adapter.service_name)
            else:
                failed_services.append(adapter.service_name)

        # Виведення підсумку
        print("\n" + "=" * 60)
        print("📊 ПІДСУМОК ВІДПРАВКИ:")
        print(f"✅ Успішно відправлено: {len(successful_services)}")
        for service in successful_services:
            print(f"   • {service}")

        if failed_services:
            print(f"❌ Не вдалося відправити: {len(failed_services)}")
            for service in failed_services:
                print(f"   • {service}")
        else:
            print("🎉 Всі повідомлення успішно відправлені!")

        return successful_services, failed_services

    def add_adapter(self, adapter: MessageSender):
        """
        Додає новий адаптер до системи.

        Args:
            adapter (MessageSender): Адаптер для додавання
        """
        self.adapters.append(adapter)
        logger.info(f"Додано новий адаптер: {adapter.service_name}")

    def remove_adapter(self, service_name: str) -> bool:
        """
        Видаляє адаптер за назвою сервісу.

        Args:
            service_name (str): Назва сервісу для видалення

        Returns:
            bool: True якщо адаптер було видалено, False інакше
        """
        for i, adapter in enumerate(self.adapters):
            if adapter.service_name == service_name:
                removed_adapter = self.adapters.pop(i)
                logger.info(
                    f"Видалено адаптер: {removed_adapter.service_name}")
                return True
        return False

    def get_active_services(self) -> List[str]:
        """
        Повертає список активних сервісів.

        Returns:
            List[str]: Список назв активних сервісів
        """
        return [adapter.service_name for adapter in self.adapters]
