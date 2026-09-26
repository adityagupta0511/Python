# ---------------- Pytest Basics ----------------

"""
Definition:
-----------
Pytest is a popular third-party Python testing framework used
to write simple, readable, and powerful tests.

Unlike `unittest`, pytest does not require test classes or
special assertion methods such as `assertEqual()`.

Pytest uses normal Python `assert` statements and automatically
discovers test files and test functions.

Syntax:
-------
import pytest

def test_something():
    assert actual == expected

Run tests:
----------
pytest

Run tests in verbose mode:
---------------------------
pytest -v

Examples:
---------
def add(a, b):
    return a + b

def test_add():
    assert add(10, 20) == 30

Logic:
------
Step 1: Install pytest using pip.
Step 2: Create a Python file whose name starts with `test_`
        or ends with `_test.py`.
Step 3: Create test functions whose names start with `test_`.
Step 4: Call the function being tested.
Step 5: Use `assert` to verify the result.
Step 6: Run the tests using the `pytest` command.

Important Points:
-----------------
1. Pytest is a third-party testing framework.
2. Install it using `pip install pytest`.
3. Test functions should normally start with `test_`.
4. Test files can start with `test_` or end with `_test.py`.
5. Pytest uses the normal Python `assert` statement.
6. Test classes are optional.
7. Pytest automatically discovers tests.
8. `pytest -v` provides detailed test output.
9. Pytest is widely used for unit and integration testing.
"""


# ---------------- Concept 1: Install Pytest ----------------

"""
Install pytest from the terminal:

pip install pytest

Check the installed version:

pytest --version
"""



# ---------------- Concept 2: Create a Function to Test ----------------

# Create the function that will be tested
def add(a, b):
    return a + b



# ---------------- Concept 3: Create a Basic Test ----------------

# Test the addition function
def test_add():
    assert add(10, 20) == 30



# ---------------- Concept 4: Test Multiple Cases ----------------

def multiply(a, b):
    return a * b


# Test positive numbers
def test_multiply_positive():
    assert multiply(5, 4) == 20

# Test with zero
def test_multiply_zero():
    assert multiply(10, 0) == 0

# Test negative numbers
def test_multiply_negative():
    assert multiply(-5, 4) == -20



# ---------------- Concept 5: Testing Different Assertions ----------------

def get_name():
    return "Aditya"


# Check equality
def test_equal():
    assert get_name() == "Aditya"

# Check inequality
def test_not_equal():
    assert get_name() != "Rahul"

# Check whether a value exists in a collection
def test_in():
    languages = ["Python", "Java", "C++"]
    assert "Python" in languages

# Check whether a value does not exist
def test_not_in():
    languages = ["Python", "Java", "C++"]
    assert "JavaScript" not in languages

# Check a Boolean condition
def test_true():
    assert 10 > 5



# ---------------- Concept 6: Testing Exceptions ----------------

def divide(a, b):
    return a / b


def test_divide_by_zero():

    # Check whether division by zero raises an exception
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)



# ---------------- Concept 7: Using Test Classes ----------------

class TestCalculator:

    # Test addition
    def test_add(self):
        assert add(10, 20) == 30

    # Test multiplication
    def test_multiply(self):
        assert multiply(5, 4) == 20



# ---------------- Concept 8: Running Pytest ----------------

"""
Run all tests:

pytest

Run tests in verbose mode:

pytest -v

Run a specific test file:

pytest test_calculator.py

Run a specific test function:

pytest test_calculator.py::test_add

Stop after the first failure:

pytest -x

Run tests and show more detailed output:

pytest -vv
"""


# ---------------- Concept 9: Pytest Test File Structure ----------------

"""
A common project structure:

project/
│
├── calculator.py
│
└── test_calculator.py

calculator.py:

def add(a, b):
    return a + b


test_calculator.py:

from calculator import add

def test_add():
    assert add(10, 20) == 30


Run:

pytest
"""



# ---------------- Concept 10: Pytest vs unittest ----------------

"""
unittest:

import unittest

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 20), 30)


pytest:

def test_add():
    assert add(10, 20) == 30


Main differences:

1. Pytest uses simple `assert` statements.
2. Pytest does not require test classes.
3. Pytest has automatic test discovery.
4. Pytest generally requires less boilerplate code.
5. unittest is part of Python's standard library.
6. pytest must be installed separately.
"""