import math
import pytest
from calculator import (
    add, subtract, multiply, divide, cube_root,
    power, natural_log, factorial,
    celsius_to_fahrenheit, fahrenheit_to_celsius,
)


# ---------- Сложение ----------
def test_add_pos():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert math.isclose(add(0.1, 0.2), 0.3)


def test_add_neg():
    with pytest.raises(TypeError):
        add("2", 3)
    with pytest.raises(TypeError):
        add(None, 1)


# ---------- Вычитание ----------
def test_subtract_pos():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    assert math.isclose(subtract(0.3, 0.1), 0.2)


def test_subtract_neg():
    with pytest.raises(TypeError):
        subtract("5", 3)
    with pytest.raises(TypeError):
        subtract(5, None)


# ---------- Умножение ----------
def test_multiply_pos():
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 100) == 0


def test_multiply_neg():
    with pytest.raises(TypeError):
        multiply("ab", 3)
    with pytest.raises(TypeError):
        multiply([1], 2)


# ---------- Деление ----------
def test_divide_pos():
    assert divide(6, 3) == 2
    assert divide(5, 2) == 2.5
    assert divide(-6, 3) == -2


def test_divide_neg():
    with pytest.raises(ValueError, match="Деление на ноль невозможно"):
        divide(1, 0)
    with pytest.raises(TypeError):
        divide("6", 3)


# ---------- Кубический корень ----------
def test_cube_root_pos():
    assert math.isclose(cube_root(27), 3.0)
    assert math.isclose(cube_root(-8), -2.0)
    assert math.isclose(cube_root(64), 4.0)
    assert cube_root(0) == 0


def test_cube_root_neg():
    with pytest.raises(TypeError):
        cube_root("27")
    with pytest.raises(TypeError):
        cube_root(None)


# ---------- Возведение в степень ----------
def test_power_pos():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -2) == 0.25
    assert math.isclose(power(9, 0.5), 3.0)
    assert power(-2, 3) == -8


def test_power_neg():
    with pytest.raises(ValueError):
        power(0, -1)
    with pytest.raises(ValueError):
        power(-8, 1 / 3)
    with pytest.raises(TypeError):
        power("2", 3)


# ---------- Натуральный логарифм ----------
def test_natural_log_pos():
    assert math.isclose(natural_log(math.e), 1.0)
    assert math.isclose(natural_log(1), 0.0)
    assert natural_log(0.5) < 0


def test_natural_log_neg():
    with pytest.raises(ValueError):
        natural_log(0)
    with pytest.raises(ValueError):
        natural_log(-5)
    with pytest.raises(TypeError):
        natural_log("1")


# ---------- Факториал ----------
def test_factorial_pos():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800


def test_factorial_neg():
    with pytest.raises(ValueError):
        factorial(-1)
    with pytest.raises(TypeError):
        factorial(2.5)
    with pytest.raises(TypeError):
        factorial("5")
    with pytest.raises(TypeError):
        factorial(True)


# ---------- Цельсий -> Фаренгейт ----------
def test_celsius_to_fahrenheit_pos():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-40) == -40


def test_celsius_to_fahrenheit_neg():
    with pytest.raises(ValueError):
        celsius_to_fahrenheit(-300)
    with pytest.raises(TypeError):
        celsius_to_fahrenheit("abc")


# ---------- Фаренгейт -> Цельсий ----------
def test_fahrenheit_to_celsius_pos():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100
    assert fahrenheit_to_celsius(-40) == -40


def test_fahrenheit_to_celsius_neg():
    with pytest.raises(ValueError):
        fahrenheit_to_celsius(-500)
    with pytest.raises(TypeError):
        fahrenheit_to_celsius(None)
