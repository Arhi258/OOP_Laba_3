#!/usr/bin/env python3
# -*- coding: utf-8 -*-


def create_message(template):
    def format_message(surname, name):
        result = template.replace("%F%", surname)
        result = result.replace("%N%", name)
        return result

    return format_message
