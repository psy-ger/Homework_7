"""
Система відправки повідомлень з підтримкою адаптерів.

Цей пакет реалізує патерн Adapter для уніфікації інтерфейсу відправки повідомлень
через різні сервіси (SMS, Email, Push-повідомлення).

Основні компоненти:
- MessageSender: Абстрактний інтерфейс для відправки повідомлень
- Адаптери: SMSAdapter, EmailAdapter, PushAdapter
- MultiMessageSender: Система для відправки через декілька сервісів
- Сервіси: SMSService, EmailService, PushService
"""

from .services import SMSService, EmailService, PushService, MessageServiceError
from .message_adapters import (
    MessageSender,
    SMSAdapter,
    EmailAdapter,
    PushAdapter,
    MultiMessageSender
)

__version__ = "1.0.0"
__author__ = "Hillel Python Pro Student"

__all__ = [
    # Сервіси
    'SMSService',
    'EmailService',
    'PushService',
    'MessageServiceError',

    # Адаптери та інтерфейси
    'MessageSender',
    'SMSAdapter',
    'EmailAdapter',
    'PushAdapter',
    'MultiMessageSender'
]
