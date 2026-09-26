# ---------------- Python Ternary Operator ----------------

"""
Definition:
-----------
The Ternary Operator is a short way to write a simple if-else statement
in a single line.

It is also called a Conditional Expression.

Syntax:
-------
value_if_true if condition else value_if_false

Example:
age = 20

result = "Adult" if age >= 18 else "Minor"

Logic:
------
Step 1: Python checks the condition.
Step 2: If the condition is True, value_if_true is selected.
Step 3: If the condition is False, value_if_false is selected.
Step 4: The selected value is stored or displayed.

Important Points:
-----------------
1. The Ternary Operator is a short form of if-else.
2. It is useful for simple conditions.
3. It follows the syntax: value_if_true if condition else value_if_false.
4. Both if and else parts are required.
5. Avoid using complex Ternary Operators because they can reduce readability.

"""


# ---------------- Concept 1: Basic Ternary Operator ----------------

# Store age
age = 20

# Check whether the person is an Adult
result = "Adult" if age >= 18 else "Minor"

print(result)



# ---------------- Concept 2: Ternary Operator with Numbers ----------------

# Store a number
number = 10

# Check whether the number is positive
result = "Positive" if number > 0 else "Negative or Zero"

print(result)



# ---------------- Concept 3: Even or Odd Number ----------------

# Store a number
number = 15

# Check whether the number is even
result = "Even" if number % 2 == 0 else "Odd"

print(result)



# ---------------- Concept 4: Maximum of Two Numbers ----------------

# Store two numbers
number1 = 20
number2 = 10

# Find the greater number
maximum = number1 if number1 > number2 else number2

print("Maximum:", maximum)



# ---------------- Concept 5: Pass or Fail ----------------

# Store marks
marks = 75

# Check whether the student passed
result = "Pass" if marks >= 40 else "Fail"

print(result)



# ---------------- Concept 6: Login Status ----------------

# Store login status
is_logged_in = True

# Check login status
result = "Welcome User" if is_logged_in else "Please Login"

print(result)



# ---------------- Concept 7: Discount Eligibility ----------------

# Store age
age = 65

# Check discount eligibility
result = "Discount Available" if age >= 60 else "No Discount"

print(result)



# --------Concept 8: Using Ternary Operator Directly in print() ----------------

# Store age
age = 16

# Check condition directly inside print()
print("Adult" if age >= 18 else "Minor")



# ---------------- Concept 9: Multiple Conditions ----------------

# Store user information
age = 20
has_id = True

# Check both conditions
result = "Access Allowed" if age >= 18 and has_id else "Access Denied"

print(result)



# ---------------- Concept 10: Using OR Condition ----------------

# Store user information
has_degree = False
has_experience = True

# Check whether at least one condition is True
result = "Eligible" if has_degree or has_experience else "Not Eligible"

print(result)



# ---------------- Concept 11: Nested Ternary Operator ----------------

# Store marks
marks = 85

# Assign grade using multiple conditions
grade = "A" if marks >= 90 else "B" if marks >= 75 else "C"

print("Grade:", grade)



# ---------------- Concept 12: Number Comparison ----------------

# Store two numbers
number1 = 20
number2 = 20

# Compare both numbers
result = (
    "Number 1 is Greater"
    if number1 > number2
    else "Number 2 is Greater"
    if number1 < number2
    else "Both Numbers are Equal"
)

print(result)



# ---------------- Concept 13: User Input Example ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check whether the user is an Adult
result = "You are an Adult" if age >= 18 else "You are a Minor"

print(result)



# ---------------- Concept 14: Real-Life Example ----------------

# Store account balance
balance = 1500
withdraw_amount = 1000

# Check whether withdrawal is possible
result = (
    "Transaction Allowed"
    if balance >= withdraw_amount
    else "Insufficient Balance"
)

print(result)