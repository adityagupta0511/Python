# ---------------- Test Cases ----------------

"""
Definition:
-----------
A Test Case is a specific set of inputs, conditions, and expected results
used to verify whether a program or function behaves correctly.

A good test case checks one particular behavior of the code and compares
the actual result with the expected result.

Syntax:
-------
def test_function():
    actual = function(input)
    expected = expected_value
    assert actual == expected

Examples:
---------
def add(a, b):
    return a + b

def test_add():
    assert add(10, 20) == 30

Logic:
------
Step 1: Identify what the function should do.
Step 2: Choose suitable input values.
Step 3: Determine the expected result.
Step 4: Run the function with the test input.
Step 5: Compare the actual result with the expected result.
Step 6: Mark the test as passed if they match.
Step 7: Investigate and fix the code if the test fails.

Important Points:
-----------------
1. A test case verifies one specific behavior of a program.
2. A test case normally contains input, an expected result, and an actual result.
3. Test cases can check normal, boundary, and invalid inputs.
4. Multiple test cases provide better coverage of a function.
5. assert is commonly used to compare actual and expected results.
6. Test cases help detect bugs before software is released.
7. Good test cases should be clear, independent, and repeatable.
8. unittest and pytest are commonly used to organize and run test cases.
"""


# ---------------- Concept 1: Basic Test Case ----------------

def add(a, b):
    return a + b


def test_add():

    # Test input and expected result
    actual = add(10, 20)
    expected = 30

    # Compare actual and expected results
    assert actual == expected


test_add()

print("Test passed")



# ---------------- Concept 2: Multiple Test Cases ----------------

def add(a, b):
    return a + b


def test_add_positive_numbers():
    assert add(10, 20) == 30


def test_add_negative_numbers():
    assert add(-10, -20) == -30


def test_add_zero():
    assert add(10, 0) == 10


# Run all test cases
test_add_positive_numbers()
test_add_negative_numbers()
test_add_zero()

print("All tests passed")



# ---------------- Concept 3: Test Case with Actual and Expected Results ----------------

def multiply(a, b):
    return a * b


def test_multiply():

    actual = multiply(5, 4)
    expected = 20

    # Verify the result
    assert actual == expected


test_multiply()

print("Multiply test passed")



# ---------------- Concept 4: Positive Test Cases ----------------

def is_even(number):
    return number % 2 == 0


def test_even_number():

    # Test a valid even number
    assert is_even(10) is True


def test_odd_number():

    # Test a valid odd number
    assert is_even(7) is False


test_even_number()
test_odd_number()

print("Positive tests passed")



# ---------------- Concept 5: Boundary Test Cases ----------------

def check_age(age):

    if age >= 18:
        return "Adult"

    return "Minor"


# Test value below the boundary
assert check_age(17) == "Minor"

# Test exact boundary value
assert check_age(18) == "Adult"

# Test value above the boundary
assert check_age(19) == "Adult"

print("Boundary tests passed")



# ---------------- Concept 6: Invalid Input Test Cases ----------------

def divide(a, b):
    return a / b


def test_divide_by_zero():

    try:
        divide(10, 0)

    except ZeroDivisionError:
        # Expected exception occurred
        return

    # Fail if no exception occurred
    assert False, "Expected ZeroDivisionError"


test_divide_by_zero()

print("Invalid input test passed")



# ---------------- Concept 7: Test Cases for a List Function ----------------

def find_max(numbers):
    return max(numbers)


def test_find_max():

    # Test normal list
    assert find_max([10, 20, 30]) == 30

    # Test negative values
    assert find_max([-10, -5, -20]) == -5

    # Test one-element list
    assert find_max([100]) == 100


test_find_max()

print("List tests passed")



# ---------------- Concept 8: Test Cases for a String Function ----------------

def reverse_string(text):
    return text[::-1]


def test_reverse_string():

    # Test normal string
    assert reverse_string("Python") == "nohtyP"

    # Test empty string
    assert reverse_string("") == ""

    # Test single character
    assert reverse_string("A") == "A"


test_reverse_string()

print("String tests passed")



# ---------------- Concept 9: Organizing Test Cases with unittest ----------------

import unittest


def add(a, b):
    return a + b


class TestAdd(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add(-10, -20), -30)

    def test_zero(self):
        self.assertEqual(add(10, 0), 10)


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 10: Test Case Categories ----------------

"""
Normal Test Case:
-----------------
Uses common valid input.

Example:
add(10, 20) -> 30


Boundary Test Case:
-------------------
Tests values at or near a limit.

Example:
age = 17
age = 18
age = 19


Invalid Test Case:
------------------
Uses input that should not be accepted.

Example:
divide(10, 0)


Edge Case:
----------
Tests unusual or extreme situations.

Example:
empty list
empty string
zero
negative numbers
very large values
"""


# ---------------- Concept 11: Test Case Structure ----------------

"""
A test case commonly contains:

1. Test Name
   Describes what is being tested.

2. Input
   Values provided to the function.

3. Expected Result
   The result that should be produced.

4. Actual Result
   The result actually produced by the program.

5. Assertion
   Compares the actual result with the expected result.


Example:

def test_add():

    # Input
    a = 10
    b = 20

    # Expected result
    expected = 30

    # Actual result
    actual = add(a, b)

    # Verify result
    assert actual == expected
"""


# ---------------- Concept 12: Test Cases Summary ----------------

"""
Test Case:

Input
  ↓
Execute Function
  ↓
Actual Result
  ↓
Compare with Expected Result
  ↓
Assertion
  ↓
Pass / Fail


Example:

Input:
10, 20

Function:
add(10, 20)

Expected:
30

Actual:
30

Result:
PASS


If:

Expected = 30
Actual = 25

Result:
FAIL
"""