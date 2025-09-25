"""
Веб-загрузчик - скрипт для завантаження веб-сторінок та збереження їх у файли.
Використовує пакет requests для HTTP-запитів з обробкою помилок.
"""

import requests
import os
import re
import argparse
import logging
from datetime import datetime
from urllib.parse import urlparse
from pathlib import Path


def setup_logging():
    """Налаштування системи логування."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('web_downloader.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def sanitize_filename(url):
    """
    Створює безпечне ім'я файлу з URL.

    Args:
        url (str): URL для перетворення

    Returns:
        str: Безпечне ім'я файлу
    """
    # Парсимо URL
    parsed = urlparse(url)

    # Створюємо базове ім'я з домену та шляху
    domain = parsed.netloc.replace('www.', '')
    path = parsed.path.strip('/')

    # Об'єднуємо домен та шлях
    if path:
        filename = f"{domain}_{path}"
    else:
        filename = domain

    # Замінюємо небезпечні символи
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    filename = re.sub(r'_+', '_', filename)  # Видаляємо подвійні підкреслення
    filename = filename.strip('_')

    # Додаємо мітку часу для унікальності
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{filename}_{timestamp}.txt"

    return filename


def download_webpage(url, output_file=None, timeout=30):
    """
    Завантажує веб-сторінку та зберігає її вміст у файл.

    Args:
        url (str): URL для завантаження
        output_file (str, optional): Ім'я вихідного файлу
        timeout (int): Тайм-аут запиту в секундах

    Returns:
        tuple: (успіх: bool, шлях до файлу: str, повідомлення: str)
    """
    logger = logging.getLogger(__name__)

    try:
        # Перевіряємо формат URL
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            logger.info(f"Додано протокол HTTPS до URL: {url}")

        logger.info(f"Розпочинаємо завантаження: {url}")

        # Виконуємо HTTP-запит
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()  # Викидає виняток для HTTP помилок

        # Створюємо ім'я файлу
        if not output_file:
            output_file = sanitize_filename(url)

        # Створюємо повний шлях
        output_dir = Path('downloaded_pages')
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / output_file

        # Визначаємо кодування
        encoding = response.encoding if response.encoding else 'utf-8'

        # Зберігаємо файл
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"URL: {url}\n")
            f.write(
                f"Завантажено: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Статус: {response.status_code}\n")
            f.write(f"Розмір: {len(response.content)} байт\n")
            f.write(f"Кодування: {encoding}\n")
            f.write("-" * 50 + "\n\n")
            f.write(response.text)

        success_msg = f"Сторінка успішно завантажена та збережена у: {output_path}"
        logger.info(success_msg)

        return True, str(output_path), success_msg

    except requests.exceptions.Timeout:
        error_msg = f"Тайм-аут запиту для {url} (>{timeout}с)"
        logger.error(error_msg)
        return False, "", error_msg

    except requests.exceptions.ConnectionError:
        error_msg = f"Помилка з'єднання: не вдається підключитися до {url}"
        logger.error(error_msg)
        return False, "", error_msg

    except requests.exceptions.HTTPError as e:
        error_msg = f"HTTP помилка {e.response.status_code}: {url}"
        logger.error(error_msg)
        return False, "", error_msg

    except requests.exceptions.RequestException as e:
        error_msg = f"Помилка запиту для {url}: {str(e)}"
        logger.error(error_msg)
        return False, "", error_msg

    except Exception as e:
        error_msg = f"Неочікувана помилка: {str(e)}"
        logger.error(error_msg)
        return False, "", error_msg


def main():
    """Основна функція програми."""
    parser = argparse.ArgumentParser(
        description="Завантажує веб-сторінки та зберігає їх у текстові файли"
    )
    parser.add_argument(
        "--url",
        required=True,
        help="URL для завантаження"
    )
    parser.add_argument(
        "--output",
        help="Ім'я вихідного файлу (необов'язково)"
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Тайм-аут запиту в секундах (за замовчуванням: 30)"
    )

    args = parser.parse_args()

    # Налаштовуємо логування
    logger = setup_logging()

    print("=" * 60)
    print("          ВЕБ-ЗАВАНТАЖУВАЧ СТОРІНОК")
    print("=" * 60)

    # Завантажуємо сторінку
    success, file_path, message = download_webpage(
        args.url,
        args.output,
        args.timeout
    )

    print(f"\nРезультат: {message}")

    if success:
        print(f"Файл збережено: {file_path}")
        # Показуємо перші рядки файлу
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()[:10]
                print("\nПерші рядки файлу:")
                print("-" * 40)
                for i, line in enumerate(lines, 1):
                    print(f"{i:2}: {line.rstrip()}")
                if len(lines) == 10:
                    print("...")
        except Exception as e:
            logger.warning(
                f"Не вдалося прочитати файл для попереднього перегляду: {e}")

    print("=" * 60)
    return 0 if success else 1


if __name__ == "__main__":
    exit(main())
