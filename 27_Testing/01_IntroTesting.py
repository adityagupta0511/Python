# ---------------- Introduction of Testing ----------------

"""
Definition:
-----------
Testing is the process of checking whether a Python program works correctly
and produces the expected results.

Testing helps find bugs, verify program behavior, and ensure that changes to
the code do not break existing functionality.

Syntax:
-------
assert condition

def test_function():
    assert actual == expected

Examples:
---------
def add(a, b):
    return a + b

assert add(10, 20) == 30

Logic:
------
Step 1: Identify what the function or program should do.
Step 2: Define expected results for different inputs.
Step 3: Run the code with test inputs.
Step 4: Compare the actual result with the expected result.
Step 5: If the results differ, investigate and fix the problem.
Step 6: Run the tests again to verify the fix.

Important Points:
-----------------
1. Testing checks whether software behaves as expected.
2. Tests can be written for individual functions or larger parts of a program.
3. A test usually compares an actual result with an expected result.
4. assert can be used for simple checks.
5. unittest is Python's built-in testing framework.
6. pytest is a popular third-party testing framework.
7. Testing helps detect bugs early.
8. Good tests should cover normal cases, edge cases, and invalid inputs.
9. Testing and debugging are different; testing finds failures, while debugging investigates their causes.
"""


# ---------------- Concept 1: Basic Testing with assert ----------------

def add(a, b):
    return a + b


# Test the expected result
assert add(10, 20) == 30

print("Test passed")



# ---------------- Concept 2: Testing Multiple Cases ----------------

def multiply(a, b):
    return a * b


# Test different inputs
assert multiply(2, 3) == 6
assert multiply(5, 4) == 20
assert multiply(10, 0) == 0

print("All tests passed")



# ---------------- Concept 3: Testing Expected and Actual Results ----------------

def subtract(a, b):
    return a - b


expected = 20
actual = subtract(50, 30)

# Compare expected and actual results
assert actual == expected

print("Test passed")



# ---------------- Concept 4: Testing Edge Cases ----------------

def divide(a, b):
    return a / b


# Test normal case
assert divide(10, 2) == 5

# Test decimal result
assert divide(5, 2) == 2.5

# Test negative values
assert divide(-10, 2) == -5

print("Edge case tests passed")



# ---------------- Concept 5: Testing Invalid Input ----------------

def divide(a, b):
    return a / b


# Test that division by zero raises an exception
try:
    divide(10, 0)

except ZeroDivisionError:
    print("Invalid input test passed")



# ---------------- Concept 6: Testing a Function with Several Conditions ----------------

def check_age(age):

    if age >= 18:
        return "Adult"

    return "Minor"


# Test both possible results
assert check_age(20) == "Adult"
assert check_age(15) == "Minor"

print("Age tests passed")



# ---------------- Concept 7: Simple Test Function ----------------

def add(a, b):
    return a + b


def test_add():
    # Check the expected result
    assert add(10, 20) == 30

    # Check another case
    assert add(-5, 5) == 0


# Run the test
test_add()

print("test_add passed")



# ---------------- Concept 8: Introduction to unittest ----------------

import unittest


def add(a, b):
    return a + b


class TestAdd(unittest.TestCase):

    def test_add(self):
        # Verify the expected result
        self.assertEqual(add(10, 20), 30)


if __name__ == "__main__":
    unittest.main()



# ---------------- Concept 9: Common unittest Assertions ----------------

"""
assertEqual(a, b)
    Checks whether a and b are equal.

assertNotEqual(a, b)
    Checks whether a and b are different.

assertTrue(condition)
    Checks whether the condition is True.

assertFalse(condition)
    Checks whether the condition is False.

assertIsNone(value)
    Checks whether the value is None.

assertIsNotNone(value)
    Checks whether the value is not None.

assertRaises(exception)
    Checks whether a specific exception is raised.
"""


# ---------------- Concept 10: Testing vs Debugging ----------------

"""
Testing:
--------
Checks whether the program produces the expected behavior.

Example:
assert add(10, 20) == 30


Debugging:
----------
Investigates why the program is producing an incorrect result.

Common debugging tools:
print()
breakpoint()
VS Code Debugger


Relationship:

Write Code
    ↓
Run Tests
    ↓
Test Passes ─────→ Code works as expected
    ↓
Test Fails
    ↓
Debug the Code
    ↓
Fix the Problem
    ↓
Run Tests Again
"""


# ---------------- Concept 11: Types of Testing ----------------

"""
Unit Testing:
-------------
Tests individual functions or small units of code.

Integration Testing:
--------------------
Tests whether multiple components work correctly together.

System Testing:
---------------
Tests the complete application.

Regression Testing:
-------------------
Checks that new changes have not broken existing functionality.

Edge Case Testing:
-------------------
Tests unusual or boundary inputs.

Example:

For a function that accepts an age:

Normal:
18, 25, 40

Boundary:
0, 18, 100

Invalid:
-5, "twenty"
"""


# ---------------- Concept 12: Testing Workflow ----------------

"""
Understand Requirement
        ↓
Write Code
        ↓
Define Expected Results
        ↓
Create Tests
        ↓
Run Tests
        ↓
Pass? ─── Yes ──→ Continue
  │
  No
  ↓
Debug
  ↓
Fix Code
  ↓
Run Tests Again
"""


# ---------------- Concept 13: Testing Summary ----------------

"""
Testing is used to verify that Python programs work correctly.

Important concepts:

assert
unittest
Unit Testing
Integration Testing
Regression Testing
Edge Case Testing
Expected Result
Actual Result

Basic example:

def add(a, b):
    return a + b

assert add(10, 20) == 30
"""