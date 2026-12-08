#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

MAX_DEGREE = 100
MAX_SIZE = MAX_DEGREE + 1


class Polinom:
    def __init__(self, size, coefficients=None):
        if isinstance(size, str) and coefficients is None:
            coefficients = size
            values = self._parse_coefficients(coefficients)
            size = max(1, len(values))
        else:
            values = (
                self._parse_coefficients(coefficients)
                if coefficients is not None
                else []
            )

        if not isinstance(size, int) or isinstance(size, bool):
            raise TypeError("Размер должен быть целым числом.")

        if size < 1 or size > MAX_SIZE:
            raise ValueError("Недопустимый размер многочлена.")

        if len(values) > size:
            raise ValueError("Количество коэффициентов превышает размер.")

        self._size = size
        self.coefficients = [0.0] * size
        self.coefficients[: len(values)] = values
        self.count = self._calculate_count()

    @staticmethod
    def _validate_coefficient(value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Коэффициент должен быть числом.")

        value = float(value)

        if not math.isfinite(value):
            raise ValueError("Коэффициент должен быть конечным числом.")

        return value

    @staticmethod
    def _parse_coefficients(coefficients):
        if isinstance(coefficients, str):
            try:
                values = (
                    [float(item.strip()) for item in coefficients.split(",")]
                    if coefficients.strip()
                    else []
                )
            except ValueError as error:
                raise ValueError("Некорректная строка коэффициентов.") from error
        elif isinstance(coefficients, (list, tuple)):
            values = coefficients
        else:
            raise TypeError("Коэффициенты должны быть строкой или списком.")

        return [Polinom._validate_coefficient(value) for value in values]

    def _calculate_count(self):
        for index in range(self._size - 1, -1, -1):
            if self.coefficients[index] != 0:
                return index + 1

        return 0

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def __getitem__(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Индекс должен быть целым числом.")

        return self.coefficients[index]

    def __setitem__(self, index, value):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Индекс должен быть целым числом.")

        self.coefficients[index] = self._validate_coefficient(value)
        self.count = self._calculate_count()

    def __str__(self):
        terms = []

        for power in range(self.count - 1, -1, -1):
            coefficient = self.coefficients[power]

            if coefficient == 0:
                continue

            absolute = abs(coefficient)

            if power == 0:
                term = f"{absolute:g}"
            elif power == 1:
                term = "x" if absolute == 1 else f"{absolute:g}x"
            else:
                term = f"x^{power}" if absolute == 1 else f"{absolute:g}x^{power}"

            if not terms:
                terms.append(("-" if coefficient < 0 else "") + term)
            else:
                sign = " - " if coefficient < 0 else " + "
                terms.append(sign + term)

        return "".join(terms) if terms else "0"

    def __repr__(self):
        return f"Polinom(size={self._size}, coefficients={self.coefficients!r})"

    def __add__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        result_size = max(self.count, other.count, 1)
        result = []

        for index in range(result_size):
            first = self.coefficients[index] if index < self.count else 0
            second = other.coefficients[index] if index < other.count else 0
            result.append(first + second)

        return Polinom(result_size, result)

    def __sub__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        result_size = max(self.count, other.count, 1)
        result = []

        for index in range(result_size):
            first = self.coefficients[index] if index < self.count else 0
            second = other.coefficients[index] if index < other.count else 0
            result.append(first - second)

        return Polinom(result_size, result)

    def __mul__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        if self.count == 0 or other.count == 0:
            return Polinom(1, [0])

        result_size = self.count + other.count - 1

        if result_size > MAX_SIZE:
            raise ValueError("Результат превышает максимальную степень.")

        result = [0.0] * result_size

        for first in range(self.count):
            for second in range(other.count):
                result[first + second] += (
                    self.coefficients[first] * other.coefficients[second]
                )

        return Polinom(result_size, result)

    def _comparison_key(self):
        return (self.count, tuple(reversed(self.coefficients[: self.count])))

    def __eq__(self, other):
        if not isinstance(other, Polinom):
            return False

        return self._comparison_key() == other._comparison_key()

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        return self._comparison_key() < other._comparison_key()

    def __le__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        return self._comparison_key() <= other._comparison_key()

    def __gt__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        return self._comparison_key() > other._comparison_key()

    def __ge__(self, other):
        if not isinstance(other, Polinom):
            return NotImplemented

        return self._comparison_key() >= other._comparison_key()

    def evaluate(self, x):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("Аргумент x должен быть числом.")

        if not math.isfinite(x):
            raise ValueError("Аргумент x должен быть конечным числом.")

        result = 0.0

        for coefficient in reversed(self.coefficients[: self.count]):
            result = result * x + coefficient

        return result

    def derivative(self):
        if self.count <= 1:
            return Polinom(1, [0])

        result = [index * self.coefficients[index] for index in range(1, self.count)]

        return Polinom(len(result), result)

    def integral(self, constant=0):
        constant = self._validate_coefficient(constant)

        result_size = max(1, self.count + 1)

        if result_size > MAX_SIZE:
            raise ValueError("Интеграл превышает максимальную степень.")

        result = [constant]

        for index in range(self.count):
            result.append(self.coefficients[index] / (index + 1))

        return Polinom(result_size, result)
