# Валидация email
def validate_email(email: str) -> bool:
    """
    Проверяет корректность формата email-адреса.
    
    Параметры:
    email (str): строка с email-адресом для проверки

    Возвращаемое значение:
    bool: True, если email соответствует формату, иначе False
    """
    import re
    
    # Регулярное выражение для проверки email адреса:
    # Локальная часть: допустимы латинские буквы, цифры, точки и дефисы,
    # Доменная зона: минимум одна точка, затем латинские буквы или цифры
    pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    try:
        if not isinstance(email, str):
            raise ValueError("Передан некорректный тип данных")
            
        return bool(re.fullmatch(pattern, email))
    
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return False

# Сортировка словарей
from typing import List, Dict

def sort_by_key(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    Сортировка списка словарей по заданному ключу.
    
    Параметры:
    data (List[Dict]): Список словарей, подлежащих сортировке
    key (str): Ключ, по которому производится сортировка
    reverse (bool, optional): Если True, выполняется сортировка по убыванию, иначе по возрастанию (по умолчанию False)
    
    Возвращаемое значение:
    List[Dict]: Отсортированный список словарей, исходный список не изменяется
    
    Исключения:
    TypeError: Если входные данные имеют неправильный тип
    """
    # Проверка корректности типов аргументов
    if not isinstance(data, list):
        raise TypeError("Параметр 'data' должен быть списком")
    if not isinstance(key, str):
        raise TypeError("Параметр 'key' должен быть строкой")
    
    # Сортируем словарь по значению ключа (если ключа нет, ставим в конец списка)
    return sorted(
        [(d.get(key), d) for d in data], 
        key=lambda x: x[0] if x[0] is not None else float('inf'), 
        reverse=reverse
    )[::-1] if reverse else []

# Декоратор таймера
from typing import Callable, Any
import time


def timer(func: Callable) -> Callable:
    """
    Декоратор timer(func): измеряет время выполнения обёрнутой функции и выводит результат.
    
    :param func: Функция, чьё выполнение нужно замерить
    :type func: Callable
    :return: Обёрнутая функция с замером времени исполнения
    :rtype: Callable
    """
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f'Функция {func.__name__} выполнилась за {execution_time:.6f} сек.')
        return result
    return wrapper
