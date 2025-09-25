# Task 7: Система відправки повідомлень з адаптерами

## 📋 Опис завдання

Реалізація системи відправки повідомлень, яка використовує **патерн Adapter** для уніфікації інтерфейсу роботи з різними сервісами (SMS, Email, Push-повідомлення). Система підтримує відправку через декілька сервісів одночасно з надійною обробкою помилок.

## 🏗️ Архітектура системи

### Основні компоненти:

1. **Сервіси** (`services.py`):
   - `SMSService` - відправка SMS
   - `EmailService` - відправка Email
   - `PushService` - відправка Push-повідомлень
   - `MessageServiceError` - базовий клас помилок

2. **Адаптери** (`message_adapters.py`):
   - `MessageSender` - абстрактний інтерфейс
   - `SMSAdapter` - адаптер для SMS
   - `EmailAdapter` - адаптер для Email
   - `PushAdapter` - адаптер для Push
   - `MultiMessageSender` - система множинної відправки

## ✨ Ключові особливості

- ✅ **Єдиний інтерфейс**: Всі адаптери реалізують `MessageSender`
- ✅ **Обробка помилок**: Кожен сервіс обробляє помилки незалежно
- ✅ **Множинна відправка**: Відправка через всі сервіси одночасно
- ✅ **Динамічне управління**: Додавання/видалення адаптерів в runtime
- ✅ **Логування**: Детальне логування всіх операцій
- ✅ **Симуляція реальних умов**: Налаштована надійність сервісів

## 🚀 Використання

### Базове використання окремих адаптерів:

```python
from task_7 import SMSService, EmailService, PushService
from task_7 import SMSAdapter, EmailAdapter, PushAdapter

# Створення сервісів
sms_service = SMSService()
email_service = EmailService()
push_service = PushService()

# Створення адаптерів
sms_adapter = SMSAdapter(sms_service, "+380123456789")
email_adapter = EmailAdapter(email_service, "user@example.com")
push_adapter = PushAdapter(push_service, "device123")

# Відправка повідомлення
message = "Привіт! Це тестове повідомлення."
sms_adapter.send_message(message)
email_adapter.send_message(message)
push_adapter.send_message(message)
```

### Використання системи множинної відправки:

```python
from task_7 import MultiMessageSender

# Створення списку адаптерів
adapters = [sms_adapter, email_adapter, push_adapter]

# Створення системи множинної відправки
multi_sender = MultiMessageSender(adapters)

# Відправка через всі сервіси
successful, failed = multi_sender.send_message_to_all(message)

print(f"Успішно: {len(successful)}")
print(f"Не вдалося: {len(failed)}")
```

### Динамічне управління адаптерами:

```python
# Додавання нового адаптера
new_sms = SMSAdapter(sms_service, "+380987654321")
multi_sender.add_adapter(new_sms)

# Видалення адаптера
removed = multi_sender.remove_adapter("SMS (+380123456789)")

# Перегляд активних сервісів
active_services = multi_sender.get_active_services()
```

## 🎯 Демонстрація

Для запуску повної демонстрації системи:

```bash
python -m task_7.main
```

### Що демонструється:

1. **Індивідуальні адаптери**: Робота кожного адаптера окремо
2. **Множинна відправка**: Відправка через всі сервіси одночасно
3. **Динамічне управління**: Додавання/видалення адаптерів
4. **Обробка помилок**: Робота з ненадійними сервісами

## 📊 Приклад виводу

```
🚀 СИСТЕМА ВІДПРАВКИ ПОВІДОМЛЕНЬ З АДАПТЕРАМИ
============================================================

🚀 Відправка повідомлення: 'Важливе оповіщення'
------------------------------------------------------------

Спроба відправки через SMS (+380123456789)...
✅ SMS відправлено на +380123456789: Важливе оповіщення

Спроба відправки через Email (user@example.com)...
📧 Email відправлено на user@example.com: Важливе оповіщення

Спроба відправки через Push (device123)...
📱 Push-повідомлення відправлено на пристрій device123: Важливе оповіщення

============================================================
📊 ПІДСУМОК ВІДПРАВКИ:
✅ Успішно відправлено: 3
   • SMS (+380123456789)
   • Email (user@example.com)
   • Push (device123)
🎉 Всі повідомлення успішно відправлені!
```

## 🔧 Налаштування надійності

Кожен сервіс можна налаштувати з різним рівнем надійності:

```python
# Високонадійні сервіси
reliable_sms = SMSService(reliability=0.99)
reliable_email = EmailService(reliability=0.98)

# Менш надійні сервіси (для тестування помилок)
unreliable_push = PushService(reliability=0.7)
```

## 📁 Структура файлів

```
task_7/
├── __init__.py          # Експорт публічного API
├── services.py          # Базові сервіси
├── message_adapters.py  # Адаптери та MultiMessageSender
├── main.py              # Демонстрація функціоналу
└── README.md            # Документація
```

## 🎨 Патерни проектування

### Adapter Pattern
- **Проблема**: Різні сервіси мають різні інтерфейси
- **Рішення**: Адаптери приводять всі сервіси до єдиного інтерфейсу `MessageSender`
- **Переваги**: Легко додавати нові типи сервісів, єдиний спосіб роботи

### Strategy Pattern (частково)
- **MultiMessageSender** може працювати з різними стратегіями відправки
- Можна легко змінювати набір активних адаптерів

## 🧪 Тестування

Система включає симуляцію реальних умов:
- Випадкові помилки мережі
- Різна швидкість відправки
- Налаштовувана надійність сервісів

## 🔍 Логування

Система веде детальне логування:
- Успішні відправки
- Помилки з описом причини
- Операції додавання/видалення адаптерів
- Загальна статистика

## 💡 Розширення системи

Для додавання нового типу повідомлень:

1. Створіть новий сервіс (наприклад, `TelegramService`)
2. Реалізуйте адаптер, що наслідує `MessageSender`
3. Додайте адаптер до `MultiMessageSender`

```python
class TelegramAdapter(MessageSender):
    def __init__(self, telegram_service, chat_id):
        self.telegram_service = telegram_service
        self.chat_id = chat_id
    
    def send_message(self, message: str) -> bool:
        # Реалізація відправки через Telegram
        pass
    
    @property
    def service_name(self) -> str:
        return f"Telegram ({self.chat_id})"
```

## 🎯 Висновки

Система демонструє:
- Правильне використання патерну Adapter
- Надійну обробку помилок
- Гнучкість та розширюваність архітектури
- Зручний інтерфейс для роботи з множинними сервісами