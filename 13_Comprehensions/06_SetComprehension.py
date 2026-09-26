# ---------------- Python - Set Comprehension ----------------
"""
Definition:
-----------
Set Comprehension is a concise way to create a Set using a single expression.
It allows us to create Set elements using a for loop and an optional condition.

Syntax:
-------
new_set = {expression for item in iterable}
new_set = {expression for item in iterable if condition}

Examples:
---------
squares = {x * x for x in range(1, 6)}
even_numbers = {x for x in range(1, 11) if x % 2 == 0}

Logic:
------
Step 1: Choose the expression that produces each Set element.
Step 2: Choose an iterable such as a List, range, or String.
Step 3: Use for to iterate through each item.
Step 4: Optionally use if to filter items.
Step 5: Python creates a new Set containing the resulting elements.
Step 6: Duplicate results are automatically removed because Sets contain unique elements.

Important Points:
-----------------
1. Set Comprehension creates a new Set.
2. It uses curly braces {}.
3. It contains an expression followed by a for loop.
4. An if condition can be used for filtering.
5. Duplicate elements are automatically removed.
6. It is usually shorter than the equivalent for loop.
7. It is useful for transforming and filtering data.
"""


# ---------------- Concept 1: Basic Set Comprehension ----------------

# Create a Set of numbers
numbers = {x for x in range(1, 6)}

# Display the Set
print(numbers)



# ---------------- Concept 2: Creating Squares Using Set Comprehension ----------------

# Create a Set of squares
squares = {x * x for x in range(1, 6)}

# Display the Set
print(squares)



# ---------------- Concept 3: Set Comprehension with Condition ----------------

# Create a Set containing only even numbers
even_numbers = {
    x
    for x in range(1, 11)
    if x % 2 == 0
}

# Display the Set
print(even_numbers)



# ---------------- Concept 4: Removing Duplicates Using Set Comprehension ----------------

# Create a List with duplicate values
numbers = [1, 2, 2, 3, 3, 4, 5, 5]

# Create a Set using Set Comprehension
unique_numbers = {x for x in numbers}

# Display the Set
print(unique_numbers)



# ---------------- Concept 5: Converting Strings to Uppercase ----------------

# Create a Set of words
words = {"python", "java", "sql"}

# Convert each word to uppercase
uppercase_words = {word.upper() for word in words}

# Display the Set
print(uppercase_words)



# ---------------- Concept 6: Filtering Strings ----------------

# Create a Set of words
words = {"Python", "AI", "Java", "SQL", "Machine"}

# Select words with more than 3 characters
long_words = {
    word
    for word in words
    if len(word) > 3
}

# Display the Set
print(long_words)