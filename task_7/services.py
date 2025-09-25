"""
Базові класи сервісів для відправки повідомлень.
Ці класи симулюють реальні сервіси SMS, Email та Push-повідомлень.
"""

import random
import time


class MessageServiceError(Exception):
    """Базовий клас для помилок сервісів повідомлень."""
    pass


class SMSService:
    """Сервіс для відправки SMS повідомлень."""

    def __init__(self, reliability=0.9):
        """
        Ініціалізація SMS сервісу.

        Args:
            reliability (float): Надійність сервісу (0.0 - 1.0)
        """
        self.reliability = reliability

    def send_sms(self, phone_number: str, message: str):
        """
        Відправка SMS на вказаний номер телефону.

        Args:
            phone_number (str): Номер телефону
            message (str): Текст повідомлення

        Raises:
            MessageServiceError: Якщо не вдалося відправити SMS
        """
        # Симуляція часу відправки
        time.sleep(0.1)

        # Симуляція можливої помилки
        if random.random() > self.reliability:
            raise MessageServiceError(
                f"Не вдалося відправити SMS на {phone_number}")

        print(f"✅ SMS відправлено на {phone_number}: {message}")


class EmailService:
    """Сервіс для відправки Email повідомлень."""

    def __init__(self, reliability=0.95):
        """
        Ініціалізація Email сервісу.

        Args:
            reliability (float): Надійність сервісу (0.0 - 1.0)
        """
        self.reliability = reliability

    def send_email(self, email_address: str, message: str):
        """
        Відправка Email на вказану адресу.

        Args:
            email_address (str): Email адреса
            message (str): Текст повідомлення

        Raises:
            MessageServiceError: Якщо не вдалося відправити Email
        """
        # Симуляція часу відправки
        time.sleep(0.15)

        # Симуляція можливої помилки
        if random.random() > self.reliability:
            raise MessageServiceError(
                f"Не вдалося відправити Email на {email_address}")

        print(f"📧 Email відправлено на {email_address}: {message}")


class PushService:
    """Сервіс для відправки Push-повідомлень."""

    def __init__(self, reliability=0.85):
        """
        Ініціалізація Push сервісу.

        Args:
            reliability (float): Надійність сервісу (0.0 - 1.0)
        """
        self.reliability = reliability

    def send_push(self, device_id: str, message: str):
        """
        Відправка Push-повідомлення на вказаний пристрій.

        Args:
            device_id (str): Ідентифікатор пристрою
            message (str): Текст повідомлення

        Raises:
            MessageServiceError: Якщо не вдалося відправити Push-повідомлення
        """
        # Симуляція часу відправки
        time.sleep(0.08)

        # Симуляція можливої помилки
        if random.random() > self.reliability:
            raise MessageServiceError(
                f"Не вдалося відправити Push на пристрій {device_id}")

        print(
            f"📱 Push-повідомлення відправлено на пристрій {device_id}: {message}")
