"""
Приклади використання веб-завантажувача.
"""

from web_downloader import download_webpage, setup_logging
import logging


def example_basic_download():
    """Базовий приклад завантаження сторінки."""
    print("=== Базовий приклад завантаження ===")

    url = "https://httpbin.org/html"
    success, file_path, message = download_webpage(url)

    print(f"Результат: {message}")
    if success:
        print(f"Файл збережено: {file_path}")


def example_with_custom_filename():
    """Приклад з користувацьким іменем файлу."""
    print("\n=== Приклад з користувацьким іменем файлу ===")

    url = "https://httpbin.org/json"
    custom_filename = "test_json_response.txt"

    success, file_path, message = download_webpage(url, custom_filename)

    print(f"Результат: {message}")
    if success:
        print(f"Файл збережено: {file_path}")


def example_error_handling():
    """Приклад обробки помилок."""
    print("\n=== Приклад обробки помилок ===")

    # Неіснуючий домен
    url = "https://thisdomaindoesnotexist12345.com"
    success, file_path, message = download_webpage(url, timeout=5)

    print(f"Результат (очікувана помилка): {message}")


def example_multiple_downloads():
    """Приклад множинного завантаження."""
    print("\n=== Приклад множинного завантаження ===")

    urls = [
        "https://httpbin.org/html",
        "https://httpbin.org/json",
        "https://httpbin.org/xml"
    ]

    results = []
    for url in urls:
        print(f"\nЗавантажуємо: {url}")
        success, file_path, message = download_webpage(url)
        results.append((url, success, file_path, message))
        print(f"  -> {message}")

    print("\n=== Підсумок ===")
    successful = sum(1 for _, success, _, _ in results if success)
    print(f"Успішно завантажено: {successful}/{len(urls)} сторінок")


def main():
    """Запуск усіх прикладів."""
    # Налаштовуємо логування
    setup_logging()

    print("ПРИКЛАДИ ВИКОРИСТАННЯ ВЕБ-ЗАВАНТАЖУВАЧА")
    print("=" * 50)

    try:
        example_basic_download()
        example_with_custom_filename()
        example_error_handling()
        example_multiple_downloads()

    except Exception as e:
        print(f"Помилка під час виконання прикладів: {e}")

    print("\n" + "=" * 50)
    print("Приклади завершено!")


if __name__ == "__main__":
    main()
