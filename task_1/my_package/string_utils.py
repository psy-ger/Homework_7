"""
Модуль рядкових утиліт, що містить функції для роботи з рядками.
"""


def to_uppercase(text):
    """
    Перетворює текст у верхній регістр.
    
    Args:
        text (str): Текст для перетворення у верхній регістр
        
    Returns:
        str: Текст, перетворений у верхній регістр
        
    Raises:
        TypeError: Якщо text не є рядком
    """
    if not isinstance(text, str):
        raise TypeError("Вхідне значення має бути рядком")
    
    return text.upper()


def strip_spaces(text):
    """
    Видаляє пробіли на початку та в кінці рядка.
    
    Args:
        text (str): Текст для видалення пробілів
        
    Returns:
        str: Текст з видаленими пробілами на початку та в кінці
        
    Raises:
        TypeError: Якщо text не є рядком
    """
    if not isinstance(text, str):
        raise TypeError("Вхідне значення має бути рядком")
    
    return text.strip()