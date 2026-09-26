# ---------------- Unit Testing ----------------

"""
Definition:
-----------
Unit Testing is the process of testing individual units of code,
such as functions, methods, or small components, to verify that
each unit works correctly.

Python provides the built-in `unittest` framework for creating
and running unit tests.

Syntax:
-------
import unittest

class TestSomething(unittest.TestCase):

    def test_something(self):
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()

Examples:
---------
A function that adds two numbers can be tested by checking
whether its actual result matches the expected result.

Logic:
------
Step 1: Create the function to be tested.
Step 2: Create a test class using unittest.TestCase.
Step 3: Create test methods whose names start with `test_`.
Step 4: Call the function inside the test.
Step 5: Use assertion methods to compare actual and expected results.
Step 6: Run the test file using unittest.

Important Points:
-----------------
1. Unit tests test small and independent parts of a program.
2. Python's built-in `unittest` module is commonly used for unit testing.
3. Test methods should normally start with `test_`.
4. Test classes should inherit from `unittest.TestCase`.
5. Assertions are used to verify expected results.
6. A test passes when the assertion condition is true.
7. A test fails when an assertion condition is false.
8. Good unit tests are small, independent, and repeatable.
"""


# ---------------- Concept 1: Import unittest ----------------

import unittest



# ---------------- Concept 2: Create a Function to Test ----------------

# Create the function that will be tested
def add(a, b):
    return a + b



# ---------------- Concept 3: Create a Test Class ----------------

# Create a test class using TestCase
class TestAddFunction(unittest.TestCase):

    # Test the addition function
    def test_add(self):
        result = add(10, 20)

        # Check whether actual and expected values are equal
        self.assertEqual(result, 30)



# ---------------- Concept 4: Run Unit Tests ----------------

# Run all test methods in the file
if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 5: Testing Multiple Cases ----------------

def multiply(a, b):
    return a * b


class TestMultiplyFunction(unittest.TestCase):

    # Test positive numbers
    def test_positive_numbers(self):
        self.assertEqual(multiply(5, 4), 20)

    # Test zero
    def test_zero(self):
        self.assertEqual(multiply(10, 0), 0)

    # Test negative numbers
    def test_negative_numbers(self):
        self.assertEqual(multiply(-5, 4), -20)


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 6: Common Assertion Methods ----------------

class TestAssertions(unittest.TestCase):

    # Check whether two values are equal
    def test_equal(self):
        self.assertEqual(10 + 5, 15)

    # Check whether two values are not equal
    def test_not_equal(self):
        self.assertNotEqual(10, 20)

    # Check whether a condition is True
    def test_true(self):
        self.assertTrue(10 > 5)

    # Check whether a condition is False
    def test_false(self):
        self.assertFalse(10 < 5)

    # Check whether a value is None
    def test_none(self):
        value = None
        self.assertIsNone(value)

    # Check whether a value is not None
    def test_not_none(self):
        value = "Python"
        self.assertIsNotNone(value)

    # Check whether an item exists in a collection
    def test_in(self):
        self.assertIn("Python", ["Java", "Python", "C++"])

    # Check whether an item does not exist
    def test_not_in(self):
        self.assertNotIn("JavaScript", ["Java", "Python", "C++"])


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 7: Testing Exceptions ----------------

def divide(a, b):
    return a / b


class TestDivideFunction(unittest.TestCase):

    # Verify that division by zero raises an exception
    def test_divide_by_zero(self):
        self.assertRaises(ZeroDivisionError, divide, 10, 0)


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 8: setUp() and tearDown() ----------------

class TestCalculator(unittest.TestCase):

    # Run before every test method
    def setUp(self):
        self.number = 10

    # Run after every test method
    def tearDown(self):
        self.number = None

    def test_addition(self):
        self.assertEqual(self.number + 5, 15)

    def test_multiplication(self):
        self.assertEqual(self.number * 2, 20)


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 9: Running Unit Tests from Command Line ----------------

"""
Run the complete test file:

python test_calculator.py

Run tests using unittest discovery:

python -m unittest

Run tests with more detailed output:

python -m unittest -v

The `-v` option means verbose mode and displays more information
about each test.
"""