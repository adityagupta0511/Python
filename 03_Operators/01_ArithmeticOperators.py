# ---------------- Python Arithmetic Operators ----------------

"""
Definition:
-----------
Arithmetic Operators are used to perform mathematical calculations on numbers.

Python provides the following Arithmetic Operators:

+   -> Addition
-   -> Subtraction
*   -> Multiplication
/   -> Division
//  -> Floor Division
%   -> Modulus
**  -> Exponentiation

Syntax:
-------
number1 operator number2

Example:
10 + 5
10 - 5
10 * 5

Logic:
------
Step 1: Store values in variables.
Step 2: Choose an Arithmetic Operator.
Step 3: Perform the mathematical operation.
Step 4: Store or display the result.

Important Points:
-----------------
1. Arithmetic Operators are used for mathematical calculations.
2. / always returns a Float value.
3. // returns the Floor Division result.
4. % returns the remainder.
5. ** is used to calculate power.

"""

# ---------------- Concept 1: Addition (+) ----------------

# Store two numbers
number1 = 10
number2 = 20

# Add both numbers
result = number1 + number2

print("Addition:", result)



# ---------------- Concept 2: Subtraction (-) ----------------

# Store two numbers
number1 = 50
number2 = 20

# Subtract number2 from number1
result = number1 - number2

print("Subtraction:", result)



# ---------------- Concept 3: Multiplication (*) ----------------

# Store two numbers
number1 = 10
number2 = 5

# Multiply both numbers
result = number1 * number2

print("Multiplication:", result)



# ---------------- Concept 4: Division (/) ----------------

# Store two numbers
number1 = 20
number2 = 4

# Divide number1 by number2
result = number1 / number2

print("Division:", result)



# ---------------- Concept 5: Floor Division (//) ----------------

# Store two numbers
number1 = 17
number2 = 5

# Divide and return the floor value
result = number1 // number2

print("Floor Division:", result)



# ---------------- Concept 6: Modulus (%) ----------------

# Store two numbers
number1 = 17
number2 = 5

# Get the remainder
result = number1 % number2

print("Modulus:", result)



# ---------------- Concept 7: Exponentiation (**) ----------------

# Store base and power
number = 2
power = 3

# Calculate the power
result = number ** power

print("Exponentiation:", result)



# ---------------- Concept 8: All Arithmetic Operators ----------------

# Store two numbers
number1 = 10
number2 = 3

# Perform Addition
print("Addition:", number1 + number2)

# Perform Subtraction
print("Subtraction:", number1 - number2)

# Perform Multiplication
print("Multiplication:", number1 * number2)

# Perform Division
print("Division:", number1 / number2)

# Perform Floor Division
print("Floor Division:", number1 // number2)

# Perform Modulus
print("Modulus:", number1 % number2)

# Perform Exponentiation
print("Exponentiation:", number1 ** number2)



# ---------------- Concept 9: Arithmetic Operators with User Input ----------------

# Take first number from the user
number1 = int(input("Enter first number: "))

# Take second number from the user
number2 = int(input("Enter second number: "))

# Display all calculations
print("Addition:", number1 + number2)
print("Subtraction:", number1 - number2)
print("Multiplication:", number1 * number2)
print("Division:", number1 / number2)
print("Floor Division:", number1 // number2)
print("Modulus:", number1 % number2)
print("Exponentiation:", number1 ** number2)