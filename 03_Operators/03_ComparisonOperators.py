# ---------------- Python Comparison Operators ----------------

"""
Definition:
-----------
Comparison Operators are used to compare two values.

The result of a comparison is always a Boolean value:
True or False.

Python provides the following Comparison Operators:

==   -> Equal to
!=   -> Not Equal to
>    -> Greater Than
<    -> Less Than
>=   -> Greater Than or Equal to
<=   -> Less Than or Equal to

Syntax:
-------
value1 operator value2

Example:
10 > 5

Logic:
------
Step 1: Store or select two values.
Step 2: Use a Comparison Operator.
Step 3: Python compares both values.
Step 4: Python returns True or False.

Important Points:
-----------------
1. Comparison Operators compare two values.
2. The result is always True or False.
3. == checks whether two values are equal.
4. = is used for assignment, while == is used for comparison.
5. Comparison Operators are commonly used with Conditional Statements and Loops.

"""


# ---------------- Concept 1: Equal To (==) ----------------

# Store two values
number1 = 10
number2 = 10

# Check whether both values are equal
result = number1 == number2

print("Equal To:", result)



# ---------------- Concept 2: Not Equal To (!=) ----------------

# Store two values
number1 = 10
number2 = 20

# Check whether both values are different
result = number1 != number2

print("Not Equal To:", result)



# ---------------- Concept 3: Greater Than (>) ----------------

# Store two values
number1 = 20
number2 = 10

# Check whether number1 is greater
result = number1 > number2

print("Greater Than:", result)



# ---------------- Concept 4: Less Than (<) ----------------

# Store two values
number1 = 10
number2 = 20

# Check whether number1 is smaller
result = number1 < number2

print("Less Than:", result)



# ---------------- Concept 5: Greater Than or Equal To (>=) ----------------

# Store two values
number1 = 20
number2 = 20

# Check whether number1 is greater than or equal to number2
result = number1 >= number2

print("Greater Than or Equal To:", result)



# ---------------- Concept 6: Less Than or Equal To (<=) ----------------

# Store two values
number1 = 10
number2 = 20

# Check whether number1 is less than or equal to number2
result = number1 <= number2

print("Less Than or Equal To:", result)



# ---------------- Concept 7: Comparing Different Numbers ----------------

# Store two numbers
number1 = 15
number2 = 10

# Perform different comparisons
print("number1 == number2:", number1 == number2)
print("number1 != number2:", number1 != number2)
print("number1 > number2:", number1 > number2)
print("number1 < number2:", number1 < number2)
print("number1 >= number2:", number1 >= number2)
print("number1 <= number2:", number1 <= number2)



# ---------------- Concept 8: Comparing Strings ----------------

# Store two Strings
name1 = "Aditya"
name2 = "Aditya"

# Compare both Strings
print("Names are Equal:", name1 == name2)

# Store another String
name3 = "Python"

# Compare different Strings
print("Names are Not Equal:", name1 != name3)



# ---------------- Concept 9: Comparing User Input ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check whether the user is an adult
print("Age is 18 or above:", age >= 18)



# ---------------- Concept 10: Comparison in Real-Life Example ----------------

# Store marks
marks = 75

# Check whether marks are enough to pass
print("Passed:", marks >= 40)

# Check whether marks are greater than 90
print("Excellent:", marks > 90)
