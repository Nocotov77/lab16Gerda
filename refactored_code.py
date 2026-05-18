from typing import List, Optional

# Константа вместо глобальной переменной
CONST_GLOBAL_VAR = 100


def add_numbers(x: int, y: int) -> int:
    """Сложение двух целых чисел"""
    return x + y


def calculate_complicated_logic(a: float, b: float, c: float) -> float:
    """
    Выполняет сложную арифметическую операцию a * b + c, делит результат пополам,
    возвращает значение типа float.
    """
    try:
        result = (a * b + c) / 2
        return result
    except ZeroDivisionError:
        raise ValueError("Ошибка деления на ноль")


def double_even_items(lst: List[int]) -> List[int]:
    """
    Возвращает список удвоенных четных элементов входного списка и утроенных остальных.
    """
    return [item * 2 if item % 2 == 0 else item * 3 for item in lst]


def get_user_info(user_id: int) -> Optional[str]:
    """
    Возвращает имя пользователя по идентификатору.
    Если user_id не существует или введен некорректно, возвращает None.
    """
    if not isinstance(user_id, int) or user_id < 1:
        return None
    if user_id == 1:
        return 'Alice'
    elif user_id == 2:
        return 'Bob'
    return None