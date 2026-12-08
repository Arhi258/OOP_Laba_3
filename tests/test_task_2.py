#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_2.polinom.module import Polinom


def test_constructor():
    polinom = Polinom(4, [1, 2, 3, 4])

    assert polinom.size() == 4
    assert polinom.count == 4
    assert polinom[0] == 1
    assert polinom[3] == 4


def test_string_constructor():
    polinom = Polinom("1, 2, 3")

    assert polinom.size() == 3
    assert polinom[0] == 1
    assert polinom[2] == 3


def test_indexing():
    polinom = Polinom(3, [1, 2, 3])

    assert polinom[1] == 2


def test_index_assignment():
    polinom = Polinom(3, [1, 2, 3])
    polinom[1] = 5

    assert polinom[1] == 5
    assert polinom.count == 3


def test_arithmetic_operations():
    first = Polinom(3, [1, 2, 3])
    second = Polinom(3, [2, 1, 1])

    assert (first + second).coefficients == [3, 3, 4]
    assert (first - second).coefficients == [-1, 1, 2]
    assert (first * second).coefficients == [2, 5, 9, 5, 3]


def test_comparison():
    first = Polinom(3, [1, 2, 3])
    second = Polinom(3, [1, 2, 4])
    third = Polinom(4, [1, 2, 3, 0])

    assert first == third
    assert first != second
    assert first < second
    assert first <= second
    assert second > first
    assert second >= first


def test_evaluate():
    polinom = Polinom(4, [1, 2, 3, 4])

    assert polinom.evaluate(2) == pytest.approx(49)


def test_derivative():
    polinom = Polinom(4, [1, 2, 3, 4])
    result = polinom.derivative()

    assert result.coefficients == [2, 6, 12]


def test_integral():
    polinom = Polinom(3, [2, 4, 6])
    result = polinom.integral()

    assert result.coefficients == [0, 2, 2, 2]


def test_zero_polynomial():
    polinom = Polinom(3, [0, 0, 0])

    assert str(polinom) == "0"
    assert polinom.count == 0
    assert polinom.evaluate(5) == 0


def test_invalid_size():
    with pytest.raises(ValueError):
        Polinom(0)

    with pytest.raises(ValueError):
        Polinom(102)


def test_invalid_coefficient():
    with pytest.raises(TypeError):
        Polinom(2, [1, "abc"])


def test_invalid_index_assignment():
    polinom = Polinom(3, [1, 2, 3])

    with pytest.raises(TypeError):
        polinom[1] = "abc"


def test_invalid_evaluate_argument():
    polinom = Polinom(2, [1, 2])

    with pytest.raises(TypeError):
        polinom.evaluate("abc")


def test_multiplication_limit():
    first = Polinom(62, [0] * 61 + [1])
    second = Polinom(41, [0] * 40 + [1])

    with pytest.raises(ValueError):
        first * second
