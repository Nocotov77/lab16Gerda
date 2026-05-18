"""
Скрипт выполняет задания лабораторной работы:
- Генерация трёх функций
- Рефакторинг "плохого" кода
- Создание тестов
- Анализ качества кода
- Генерация документации
"""

import json
from gigachat_client import GigaChatAssistant

assistant = GigaChatAssistant()

# ========== B. Генерация функций ==========
print("=" * 50)
print("ГЕНЕРАЦИЯ ФУНКЦИЙ")
print("=" * 50)

description_email = """
Функция validate_email(email: str) -> bool, которая проверяет корректность email-адреса.
Проверка должна включать:
- соответствие регулярному выражению (локальная часть@домен.зона)
- домен должен содержать точку и допустимые символы
- допускаются только латинские буквы, цифры, точки, дефисы и символ @
Верни True, если адрес валидный, иначе False.
"""
code_email = assistant.generate_code(description_email)

description_sort = """
Функция sort_by_key(data: List[Dict], key: str, reverse: bool = False) -> List[Dict],
которая принимает список словарей и ключ для сортировки.
Функция должна возвращать новый отсортированный список (исходный не менять).
Если ключ отсутствует в словаре, такой элемент помещается в конец списка при сортировке по возрастанию.
Добавь проверку типов: если data не список или key не строка, выбрасывается TypeError.
"""
code_sort = assistant.generate_code(description_sort)

description_timer = """
Декоратор timer(func), который измеряет время выполнения обёрнутой функции в секундах.
Декоратор должен выводить сообщение формата: "Функция <имя_функции> выполнилась за <время> сек."
и возвращать результат функции без изменений.
Декоратор должен корректно работать с функциями, имеющими позиционные и именованные аргументы.
"""
code_timer = assistant.generate_code(description_timer)

with open("generated_code.py", "w", encoding="utf-8") as f:
    f.write("# Валидация email\n")
    f.write(code_email + "\n\n")
    f.write("# Сортировка словарей\n")
    f.write(code_sort + "\n\n")
    f.write("# Декоратор таймера\n")
    f.write(code_timer + "\n")

print("generated_code.py сохранён\n")

# ========== C. Рефакторинг ==========
print("=" * 50)
print("РЕФАКТОРИНГ")
print("=" * 50)

bad_code = """def f(x,y):
    # Сложение чисел
    z=x+y
    return z

def calc(a,b,c):
    # Какая-то сложная логика
    res1=a*b
    res2=res1+c
    res3=res2/2
    # TODO: Добавить обработку
    return res3

# Глобальная переменная
g=100

def process(lst):
    # Обработка списка
    res=[]
    for i in range(len(lst)):
        if lst[i]%2==0:
            res.append(lst[i]*2)
        else:
            res.append(lst[i]*3)
    return res

def get_user(id):
    # Получение пользователя (заглушка)
    if id==1:
        return "Alice"
    elif id==2:
        return "Bob"
    else:
        return None
"""

refactored = assistant.refactor_code(
    bad_code,
    requirements="""
    1. Переименуй функции и переменные в осмысленные имена
    2. Добавь аннотации типов
    3. Добавь docstring для каждой функции
    4. Замени глобальную переменную на константу
    5. Добавь обработку ошибок в get_user (если ID не число или меньше 1)
    6. Убери цикл for i in range(len(lst)), замени на for item in lst
    """
)

with open("refactored_code.py", "w", encoding="utf-8") as f:
    f.write(refactored)

print("refactored_code.py сохранён\n")

# ========== D. Генерация тестов ==========
print("=" * 50)
print("ГЕНЕРАЦИЯ ТЕСТОВ")
print("=" * 50)

tests = assistant.generate_tests(refactored, framework="pytest")

with open("test_refactored.py", "w", encoding="utf-8") as f:
    f.write(tests)

print("test_refactored.py сохранён (запуск: pytest test_refactored.py -v)\n")

# ========== E. Анализ кода ==========
print("=" * 50)
print("АНАЛИЗ КОДА")
print("=" * 50)

code_to_analyze = code_email + "\n\n" + code_sort + "\n\n" + code_timer
analysis = assistant.analyze_code(code_to_analyze)

with open("analysis.json", "w", encoding="utf-8") as f:
    json.dump(analysis, f, ensure_ascii=False, indent=2)

for category, issues in analysis.items():
    print(f"\n{category.upper()}:")
    for issue in issues:
        print(f"  - {issue}")

# ========== F. Генерация документации ==========
print("\n" + "=" * 50)
print("ГЕНЕРАЦИЯ README")
print("=" * 50)

readme = assistant.generate_documentation(code_email + "\n" + code_sort + "\n" + code_timer, doc_type="readme")

with open("README_generated.md", "w", encoding="utf-8") as f:
    f.write(readme)

print("README_generated.md создан\n")