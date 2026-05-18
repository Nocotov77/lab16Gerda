import pytest
from my_module import (
    add_numbers,
    calculate_complicated_logic,
    double_even_items,
    get_user_info
)

# Тестируем функцию сложения
@pytest.mark.parametrize('x,y,expected', [
    (5, 7, 12),
    (-4, 9, 5),
    (0, 0, 0),
    (100, 100, 200),
])
def test_add_numbers(x, y, expected):
    assert add_numbers(x, y) == expected

# Проверка корректности сложных вычислений
@pytest.mark.parametrize('a,b,c,expected', [
    (2, 3, 4, 5),  # Нормальные значения
    (1, 0, 1, 1),  # Ноль во втором множителе
    (1, 1, 0, 1),  # Ноль в третьем числе
    (1, 1, 1, 1),  # Все числа равны единице
])
def test_calculate_complicated_logic(a, b, c, expected):
    assert calculate_complicated_logic(a, b, c) == expected

# Проверяем поведение при делении на ноль
def test_zero_division():
    with pytest.raises(ValueError, match="Ошибка деления на ноль"):
        calculate_complicated_logic(1, 1, 0)

# Тестируем работу удвоения чётных чисел и умножение нечётных
@pytest.mark.parametrize('lst,expected', [
    ([1, 2, 3], [6, 4, 9]),
    ([0, 4, 8, 10], [0, 8, 24, 20]),
    ([-2, 3, 4, 5], [-4, 9, 8, 15])
])
def test_double_even_items(lst, expected):
    assert double_even_items(lst) == expected

# Тестирование разных id пользователей
@pytest.mark.parametrize('user_id,expected', [
    (1, 'Alice'),
    (2, 'Bob'),
    (3, None),
    ('a', None),
    (0, None),
    (-1, None)
])
def test_get_user_info(user_id, expected):
    assert get_user_info(user_id) == expected