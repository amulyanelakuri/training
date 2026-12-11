# file: app.py                    file: test_app.py
# ----------------                ---------------------
#                                 import pytest
#                                 from app import get_operation
# def get_operation(url):         def test_demo1():
#       ....                              ... get_operation()
# ---------------------
#
#                                from app import *

def shunt(function):
    def wrapper():
        result = function()
        print(result.upper())
    return wrapper

@shunt
def greet():
    return "hello world"

greet() 