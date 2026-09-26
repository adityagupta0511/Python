# ---------------- Python - Generator Expressions ----------------
"""
Definition:
-----------
A Generator Expression is a concise way to create a Generator.
It is similar to List Comprehension, but it produces values one at a time
instead of creating the complete collection in memory.

Syntax:
-------
generator = (expression for item in iterable)
generator = (expression for item in iterable if condition)

Examples:
---------
squares = (x * x for x in range(1, 6))
even_numbers = (x for x in range(1, 11) if x % 2 == 0)

Logic:
------
Step 1: Choose the expression.
Step 2: Choose the iterable.
Step 3: Use for to iterate through the iterable.
Step 4: Optionally use if to filter values.
Step 5: The Generator produces each value only when requested.

Important Points:
-----------------
1. Generator Expressions use parentheses ().
2. They produce values lazily, one at a time.
3. They use less memory than List Comprehensions for large data.
4. Values can be accessed using next() or a for loop.
5. A Generator Expression can be converted into a List using list().
6. Once a Generator is exhausted, its values cannot be accessed again.
7. Generator Expressions are useful when working with large amounts of data.
"""


# ---------------- Concept 1: Basic Generator Expression ----------------

# Create a Generator Expression
numbers = (x for x in range(1, 6))

# Display the Generator object
print(numbers)

# Get values using a for loop
for number in numbers:
    print(number)



# ---------------- Concept 2: Generator Expression with Calculation ----------------

# Create a Generator of squares
squares = (x * x for x in range(1, 6))

# Display generated values
for square in squares:
    print(square)



# ---------------- Concept 3: Accessing Generator Values Using next() ----------------

# Create a Generator
numbers = (x for x in range(1, 6))

# Access values one at a time
print(next(numbers))
print(next(numbers))
print(next(numbers))



# ---------------- Concept 4: Generator Expression with Condition ----------------

# Create a Generator containing even numbers
even_numbers = (
    x
    for x in range(1, 11)
    if x % 2 == 0
)

# Display generated values
for number in even_numbers:
    print(number)



# ---------------- Concept 5: Generator Expression with Strings ----------------

# Create a List of words
words = ["python", "java", "sql"]

# Create a Generator that converts words to uppercase
uppercase_words = (word.upper() for word in words)

# Display generated values
for word in uppercase_words:
    print(word)



# ---------------- Concept 6: Generator Expression vs List Comprehension ----------------

# List Comprehension creates the complete List immediately
squares_list = [x * x for x in range(1, 6)]

# Generator Expression produces values when needed
squares_generator = (x * x for x in range(1, 6))

# Display both
print(squares_list)
print(squares_generator)



# ---------------- Concept 7: Converting a Generator into a List ----------------

# Create a Generator
numbers = (x * 2 for x in range(1, 6))

# Convert the Generator into a List
result = list(numbers)

# Display the List
print(result)



# ---------------- Concept 8: Using a Generator with sum() ----------------

# Create a Generator
numbers = (x for x in range(1, 6))

# Calculate the sum
total = sum(numbers)

# Display the result
print(total)