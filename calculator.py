import math


def _check_number(*values):
    """Проверка, что все аргументы - числа (int или float, но не bool)."""
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError(f"Ожидалось число, получено: {type(v).__name__}")


def add(a, b):
    _check_number(a, b)
    return a + b


def subtract(a, b):
    _check_number(a, b)
    return a - b


def multiply(a, b):
    _check_number(a, b)
    return a * b


def divide(a, b):
    _check_number(a, b)
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def cube_root(a):
    _check_number(a)
    return math.cbrt(a)


def power(a, b):
    _check_number(a, b)
    if a == 0 and b < 0:
        raise ValueError("Ноль нельзя возводить в отрицательную степень")
    if a < 0 and b != int(b):
        raise ValueError("Отрицательное число нельзя возводить в дробную степень")
    return a ** b


def natural_log(a):
    _check_number(a)
    if a <= 0:
        raise ValueError("Логарифм определен только для положительных чисел")
    return math.log(a)


def factorial(a):
    if isinstance(a, bool) or not isinstance(a, int):
        raise TypeError("Факториал определен только для целых чисел")
    if a < 0:
        raise ValueError("Факториал отрицательного числа не определен")
    return math.factorial(a)


def celsius_to_fahrenheit(c):
    _check_number(c)
    if c < -273.15:
        raise ValueError("Температура ниже абсолютного нуля")
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    _check_number(f)
    if f < -459.67:
        raise ValueError("Температура ниже абсолютного нуля")
    return (f - 32) * 5 / 9


def main():
    operations = {
        "1": ("Сложение", add, 2),
        "2": ("Вычитание", subtract, 2),
        "3": ("Умножение", multiply, 2),
        "4": ("Деление", divide, 2),
        "5": ("Кубический корень", cube_root, 1),
        "6": ("Степень", power, 2),
        "7": ("Натуральный логарифм", natural_log, 1),
        "8": ("Факториал", factorial, 1),
        "9": ("Цельсий -> Фаренгейт", celsius_to_fahrenheit, 1),
        "10": ("Фаренгейт -> Цельсий", fahrenheit_to_celsius, 1),
    }
    while True:
        print("\n=== Калькулятор ===")
        for key, (name, _, _) in operations.items():
            print(f"{key}. {name}")
        print("0. Выход")
        choice = input("Выберите операцию: ").strip()
        if choice == "0":
            break
        if choice not in operations:
            print("Неверный пункт меню")
            continue
        name, func, argc = operations[choice]
        try:
            if func is factorial:
                text = input("Введите целое число: ")
                if not text.strip().lstrip("-").isdigit():
                    raise TypeError("Факториал определен только для целых чисел")
                args = [int(text)]
            else:
                args = [float(input(f"Введите число {i + 1}: ")) for i in range(argc)]
            result = func(*args)
            if isinstance(result, float):
                result = round(result, 10)
            print("Результат:", result)
        except (ValueError, TypeError, ZeroDivisionError) as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
