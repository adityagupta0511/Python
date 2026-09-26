# ---------------- assert Statement ----------------

"""
Definition:
-----------
The `assert` statement is used to check whether a condition is true.
If the condition is `True`, the program continues normally.
If the condition is `False`, Python raises an `AssertionError`.

Syntax:
-------
assert condition
assert condition, "error message"

Examples:
---------
assert age >= 18
assert age >= 18, "Age must be 18 or above."

Logic:
------
Step 1: Write a condition using `assert`.
Step 2: Python evaluates the condition.
Step 3: If the condition is `True`, execution continues.
Step 4: If the condition is `False`, Python raises `AssertionError`.
Step 5: An optional error message can explain why the assertion failed.

Important Points:
-----------------
1. `assert` is used to verify assumptions or conditions.
2. `assert` does nothing when the condition is `True`.
3. `assert` raises `AssertionError` when the condition is `False`.
4. An optional error message can be provided.
5. `assert` is commonly used for debugging and testing.
6. `assert` should not be used as the main way to validate user input.
7. Assertions can be disabled when Python runs in optimized mode.
"""


# ---------------- Concept 1: Basic assert ----------------

age = 20

# Check whether age is at least 18
assert age >= 18

print("Age is valid.")



# ---------------- Concept 2: assert with False Condition ----------------

age = 15

try:
    # This condition is False
    assert age >= 18

except AssertionError:
    # Handle the failed assertion
    print("Assertion failed.")

print("Program continues...")



# ---------------- Concept 3: assert with Error Message ----------------

age = 15

try:
    # Check age and provide an error message
    assert age >= 18, "Age must be 18 or above."

except AssertionError as error:
    # Display the assertion message
    print("Error:", error)



# ---------------- Concept 4: assert for Debugging ----------------

number = 10

# Verify that the number is positive
assert number > 0, "Number must be positive."

print("Number is positive.")



# ---------------- Concept 5: assert in a Function ----------------

def calculate_square(number):
    # Verify that input is a number
    assert isinstance(number, (int, float)), "Input must be a number."

    # Calculate square
    return number ** 2


print("Square:", calculate_square(5))



# ---------------- Concept 6: assert vs raise ----------------

age = 15

# assert is mainly used to check assumptions during development
try:
    assert age >= 18, "Age should be 18 or above."

except AssertionError as error:
    print("AssertionError:", error)


# raise is used when the program intentionally needs to generate an exception
try:
    if age < 18:
        raise ValueError("Age must be 18 or above.")

except ValueError as error:
    print("ValueError:", error)