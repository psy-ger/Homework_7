"""
Мій Пакет - простий Python пакет для математичних та рядкових утиліт.
"""

__version__ = "1.0.0"
__author__ = "Your Name"

# Імпортуємо основні функції, щоб зробити їх доступними на рівні пакету
from .math_utils import factorial, gcd
from .string_utils import to_uppercase, strip_spaces

__all__ = ['factorial', 'gcd', 'to_uppercase', 'strip_spaces']