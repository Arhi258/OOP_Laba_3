#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tasks.task_1.closure.module import create_message


def test_create_message():
    formatter = create_message("Уважаемый %F%, %N%!")
    assert formatter("Иванов", "Иван") == "Уважаемый Иванов, Иван!"


def test_create_message_custom_template():
    formatter = create_message("%N% %F%")
    assert formatter("Петров", "Пётр") == "Пётр Петров"


def test_create_message_multiple_calls():
    formatter = create_message("Привет, %N% %F%!")

    assert formatter("Иванов", "Иван") == "Привет, Иван Иванов!"
    assert formatter("Петров", "Пётр") == "Привет, Пётр Петров!"
