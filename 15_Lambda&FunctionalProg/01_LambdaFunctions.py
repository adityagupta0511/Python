# ---------------- Lambda Functions ----------------

"""
Definition:
-----------
A Lambda Function is a small anonymous function that is defined using the `lambda` keyword.
It is mainly used when a simple function is needed for a short operation.

Syntax:
-------
lambda arguments: expression

Examples:
---------
square = lambda number: number ** 2
add = lambda a, b: a + b
is_even = lambda number: number % 2 == 0

Logic:
------
Step 1: Write the `lambda` keyword.
Step 2: Provide one or more arguments.
Step 3: Use `:` to separate arguments from the expression.
Step 4: Write a single expression.
Step 5: The result of the expression is automatically returned.

Important Points:
-----------------
1. Lambda functions are anonymous functions.
2. They are created using the `lambda` keyword.
3. A lambda can have multiple arguments.
4. A lambda contains only one expression.
5. The expression result is automatically returned.
6. Lambda functions are useful for short and simple operations.
7. Lambda functions are commonly used with `map()`, `filter()`, `sorted()`, and similar functions.
"""


# ---------------- Concept 1: Basic Lambda Function ----------------

# Create a lambda function to calculate square
square = lambda number: number ** 2

# Call the lambda function
print("Square:", square(5))



# ---------------- Concept 2: Lambda Function with Multiple Arguments ----------------

# Create a lambda function with two arguments
add = lambda a, b: a + b

# Pass two values to the lambda function
print("Sum:", add(10, 20))



# ---------------- Concept 3: Lambda Function with Multiple Operations ----------------

# Perform addition and multiplication in one expression
calculate = lambda a, b: (a + b) * 2

# Call the lambda function
print("Result:", calculate(10, 5))



# ---------------- Concept 4: Lambda Function with Condition ----------------

# Check whether a number is even
is_even = lambda number: number % 2 == 0

# Test the condition
print("Is Even:", is_even(10))
print("Is Even:", is_even(7))



# ---------------- Concept 5: Lambda with map() ----------------

# Create a list of numbers
numbers = [1, 2, 3, 4, 5]

# Apply square operation to every element
squares = list(map(lambda number: number ** 2, numbers))

# Display the new list
print("Squares:", squares)



# ---------------- Concept 6: Lambda with filter() ----------------

# Create a list of numbers
numbers = [1, 2, 3, 4, 5, 6]

# Keep only even numbers
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

# Display the filtered list
print("Even Numbers:", even_numbers)



# ---------------- Concept 7: Lambda with sorted() ----------------

# Create a list of students with their marks
students = [
    ("Aditya", 85),
    ("Rahul", 92),
    ("Aman", 78),
    ("Priya", 95)
]

# Sort students according to marks
students_sorted = sorted(students, key=lambda student: student[1])

# Display the sorted list
print("Sorted Students:", students_sorted)



# ---------------- Concept 8: Lambda vs Normal Function ----------------

# Normal function
def square_function(number):
    return number ** 2


# Lambda function
square_lambda = lambda number: number ** 2

# Compare both functions
print("Normal Function:", square_function(5))
print("Lambda Function:", square_lambda(5))