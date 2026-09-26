# ---------------- Assertions ----------------

"""
Definition:
-----------
An Assertion is a statement used to check whether a condition is true.
Python uses the assert keyword for assertions.

If the condition is True, the program continues normally.
If the condition is False, Python raises an AssertionError.

Assertions are mainly useful for debugging, testing assumptions, and checking
conditions that should always be true during program execution.

Syntax:
-------
assert condition
assert condition, "error message"

Examples:
---------
age = 20
assert age >= 18

age = 15
assert age >= 18, "Age must be 18 or above"

Logic:
------
Step 1: Write a condition that should be true.
Step 2: Python evaluates the condition.
Step 3: If the condition is True, execution continues.
Step 4: If the condition is False, AssertionError is raised.
Step 5: An optional error message can explain why the assertion failed.

Important Points:
-----------------
1. The assert keyword is used to create an assertion.
2. A successful assertion produces no output by itself.
3. A failed assertion raises AssertionError.
4. An optional message can be provided after the condition.
5. Assertions are useful for debugging and testing assumptions.
6. Assertions should not be used as the main mechanism for validating untrusted user input.
7. Assertions can be disabled when Python is run with optimization, so important runtime validation should use normal conditions and exceptions.
"""


# ---------------- Concept 1: Basic Assertion ----------------

age = 20

# Check that age is at least 18
assert age >= 18

print("Assertion passed")



# ---------------- Concept 2: Failed Assertion ----------------

age = 15

# This assertion fails
# assert age >= 18

"""
Result:

AssertionError

The program stops because the condition is False.
"""



# ---------------- Concept 3: Assertion with an Error Message ----------------

age = 15

# Provide a message when the assertion fails
# assert age >= 18, "Age must be 18 or above"

"""
Result:

AssertionError: Age must be 18 or above
"""



# ---------------- Concept 4: Assertion with Comparison ----------------

number = 10

# Check the expected value
assert number == 10

print("Number is correct")



# ---------------- Concept 5: Assertion for Function Results ----------------

def add(a, b):
    return a + b


result = add(10, 20)

# Verify the function result
assert result == 30

print("Addition test passed")



# ---------------- Concept 6: Multiple Assertions ----------------

def calculate_total(price, quantity):
    return price * quantity


result = calculate_total(100, 5)

# Check multiple conditions
assert result == 500
assert result > 0
assert isinstance(result, int)

print("All assertions passed")



# ---------------- Concept 7: Assertion with Lists ----------------

numbers = [10, 20, 30, 40, 50]

# Check the number of elements
assert len(numbers) == 5

# Check whether the first element is correct
assert numbers[0] == 10

# Check whether the last element is correct
assert numbers[-1] == 50

print("List assertions passed")



# ---------------- Concept 8: Assertion for Data Types ----------------

age = 20
name = "Aditya"

# Verify the data types
assert isinstance(age, int)
assert isinstance(name, str)

print("Data type assertions passed")



# ---------------- Concept 9: Assertion in a Function ----------------

def calculate_average(numbers):

    # Verify that the list is not empty
    assert len(numbers) > 0, "List cannot be empty"

    return sum(numbers) / len(numbers)


average = calculate_average([80, 90, 100])

print("Average:", average)



# ---------------- Concept 10: Assertion for Preconditions ----------------

def withdraw(balance, amount):

    # Check conditions required before processing
    assert amount > 0, "Amount must be positive"
    assert amount <= balance, "Insufficient balance"

    return balance - amount


balance = 1000

result = withdraw(balance, 500)

print("Remaining balance:", result)



# ---------------- Concept 11: Assertion for Postconditions ----------------

def add(a, b):

    result = a + b

    # Verify the expected result before returning
    assert result >= a

    return result


result = add(10, 20)

print("Result:", result)



# ---------------- Concept 12: Assertions in Testing ----------------

def multiply(a, b):
    return a * b


def test_multiply():

    # Test different expected results
    assert multiply(2, 3) == 6
    assert multiply(5, 4) == 20
    assert multiply(10, 0) == 0


# Run the test
test_multiply()

print("All tests passed")



# ---------------- Concept 13: AssertionError Handling ----------------

try:

    # This condition is false
    assert 10 < 5, "10 is not less than 5"

except AssertionError as error:

    # Handle the assertion error
    print("Assertion failed:", error)



# ---------------- Concept 14: assert vs if ----------------

"""
Using assert:

assert age >= 18, "Age must be 18 or above"


Using if:

if age < 18:
    raise ValueError("Age must be 18 or above")


Important Difference:

assert
    Mainly used for debugging, development, and internal assumptions.

if + exception
    Used when the program must reliably validate runtime input or conditions.
"""


# ---------------- Concept 15: Assertions Summary ----------------

"""
Basic Syntax:

assert condition

Example:

assert 10 > 5


With Message:

assert condition, "Error message"

Example:

assert age >= 18, "Age must be 18 or above"


Result:

Condition True
      ↓
Assertion passes
      ↓
Program continues


Condition False
      ↓
AssertionError
      ↓
Program stops unless the error is handled


Common Uses:

1. Testing function results.
2. Checking internal assumptions.
3. Checking preconditions.
4. Checking postconditions.
5. Debugging.
6. Writing simple tests.
"""