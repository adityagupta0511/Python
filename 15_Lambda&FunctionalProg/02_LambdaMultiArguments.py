# ---------------- Lambda with Multiple Arguments ----------------

"""
Definition:
-----------
A lambda function can accept multiple arguments.
The arguments are separated by commas and are used inside a single expression.

Syntax:
-------
lambda argument1, argument2: expression

Examples:
---------
add = lambda a, b: a + b
multiply = lambda a, b: a * b
calculate = lambda a, b, c: a + b + c

Logic:
------
Step 1: Define multiple arguments after `lambda`.
Step 2: Separate the arguments using commas.
Step 3: Write one expression after `:`.
Step 4: Pass the required values when calling the lambda function.

Important Points:
-----------------
1. A lambda function can accept multiple arguments.
2. Arguments are separated by commas.
3. A lambda function can contain only one expression.
4. The expression result is automatically returned.
5. The number of arguments passed should match the required arguments.
"""


# ---------------- Concept 1: Lambda with Two Arguments ----------------

# Add two numbers
add = lambda a, b: a + b

# Pass two values to the lambda function
print("Sum:", add(10, 20))



# ---------------- Concept 2: Lambda with Three Arguments ----------------

# Add three numbers
add_three = lambda a, b, c: a + b + c

# Pass three values to the lambda function
print("Sum:", add_three(10, 20, 30))



# ---------------- Concept 3: Lambda for Multiplication ----------------

# Multiply two numbers
multiply = lambda a, b: a * b

# Pass two values to the lambda function
print("Product:", multiply(5, 4))



# ---------------- Concept 4: Lambda with Multiple Operations ----------------

# Perform addition and multiplication
calculate = lambda a, b: (a + b) * 2

# Pass two values to the lambda function
print("Result:", calculate(10, 5))



# ---------------- Concept 5: Lambda with Different Data Types ----------------

# Combine a string and a number
display = lambda name, age: f"{name} is {age} years old"

# Pass string and integer values
print(display("Aditya", 20))