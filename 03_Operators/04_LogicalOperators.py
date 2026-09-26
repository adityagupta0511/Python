# ---------------- Python Logical Operators ----------------

"""
Definition:
-----------
Logical Operators are used to combine multiple conditions.

Python provides three Logical Operators:

and  -> Returns True if both conditions are True.
or   -> Returns True if at least one condition is True.
not  -> Reverses the Boolean result.

Syntax:
-------
condition1 and condition2
condition1 or condition2
not condition

Example:
age >= 18 and age <= 60

Logic:
------
Step 1: Create one or more conditions.
Step 2: Use a Logical Operator.
Step 3: Python evaluates the conditions.
Step 4: Python returns True or False.

Important Points:
-----------------
1. and returns True only when all conditions are True.
2. or returns True when at least one condition is True.
3. not reverses True to False and False to True.
4. Logical Operators are commonly used with if statements.
5. Logical Operators help combine multiple conditions.

"""


# ---------------- Concept 1: AND Operator ----------------

# Store two conditions
condition1 = True
condition2 = True

# Both conditions must be True
result = condition1 and condition2

print("AND Result:", result)



# ---------------- Concept 2: AND Operator with False ----------------

# Store Boolean values
condition1 = True
condition2 = False

# AND returns False if one condition is False
result = condition1 and condition2

print("AND Result:", result)



# ---------------- Concept 3: OR Operator ----------------

# Store two conditions
condition1 = True
condition2 = False

# At least one condition must be True
result = condition1 or condition2

print("OR Result:", result)



# ---------------- Concept 4: OR Operator with False ----------------

# Store Boolean values
condition1 = False
condition2 = False

# OR returns False when both conditions are False
result = condition1 or condition2

print("OR Result:", result)



# ---------------- Concept 5: NOT Operator ----------------

# Store a Boolean value
condition = True

# NOT reverses the Boolean value
result = not condition

print("NOT Result:", result)



# ---------------- Concept 6: AND with Comparison Operators ----------------

# Store age
age = 20

# Check whether age is between 18 and 60
result = age >= 18 and age <= 60

print("Eligible Age:", result)



# ---------------- Concept 7: OR with Comparison Operators ----------------

# Store marks
marks = 85

# Check whether marks meet either condition
result = marks >= 90 or marks >= 80

print("Good Marks:", result)



# ---------------- Concept 8: NOT with Comparison Operators ----------------

# Store age
age = 15

# Check whether age is not greater than or equal to 18
result = not age >= 18

print("Not Adult:", result)



# ---------------- Concept 9: Multiple Conditions Using AND ----------------

# Store user information
age = 25
has_id = True

# Check whether both conditions are True
result = age >= 18 and has_id

print("Allowed:", result)



# ---------------- Concept 10: Multiple Conditions Using OR ----------------

# Store user information
has_degree = False
has_experience = True

# Check whether at least one condition is True
result = has_degree or has_experience

print("Eligible:", result)



# ---------------- Concept 11: Combining AND and OR ----------------

# Store values
age = 20
has_id = True
has_permission = False

# Combine multiple conditions
result = (age >= 18 and has_id) or has_permission

print("Access Allowed:", result)



# ---------------- Concept 12: Logical Operators with User Input ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Take student status
is_student = input("Are you a student (yes/no): ")

# Check both conditions
result = age >= 18 and is_student == "yes"

print("Eligible Student:", result)



# ---------------- Concept 13: Truth Table for AND ----------------

print("True and True:", True and True)
print("True and False:", True and False)
print("False and True:", False and True)
print("False and False:", False and False)



# ---------------- Concept 14: Truth Table for OR ----------------

print("True or True:", True or True)
print("True or False:", True or False)
print("False or True:", False or True)
print("False or False:", False or False)



# ---------------- Concept 15: Truth Table for NOT ----------------

print("not True:", not True)
print("not False:", not False)