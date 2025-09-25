"""
Модуль математичних утиліт, що містить математичні функції.
"""


def factorial(n):
    """
    Обчислює факторіал числа.
    
    Args:
        n (int): Число для обчислення факторіала
        
    Returns:
        int: Факторіал числа n
        
    Raises:
        ValueError: Якщо n є від'ємним числом
        TypeError: Якщо n не є цілим числом
    """
    if not isinstance(n, int):
        raise TypeError("Вхідне значення має бути цілим числом")
    
    if n < 0:
        raise ValueError("Факторіал не визначений для від'ємних чисел")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result


def gcd(a, b):
    """
    Знаходить найбільший спільний дільник (НСД) двох чисел за допомогою алгоритму Евкліда.
    
    Args:
        a (int): Перше число
        b (int): Друге число
        
    Returns:
        int: Найбільший спільний дільник чисел a та b
        
    Raises:
        TypeError: Якщо a або b не є цілими числами
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Обидва вхідні значення мають бути цілими числами")
    
    # Переконуємось, що працюємо з додатними числами
    a, b = abs(a), abs(b)
    
    # Алгоритм Евкліда
    while b:
        a, b = b, a % b
    
    return a